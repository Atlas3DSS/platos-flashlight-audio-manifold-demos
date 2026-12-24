"""Offline integrity verifier for the Plato's Flashlight audio archive.

Validates SHA-256 manifests, Wave 1 and Wave 2 JSON catalogs, audio file
presence, and numerical invariants of the 102-language geodesic atlas NPZ
bundle without requiring GPUs, model weights, or network access.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
import hashlib
import json
from pathlib import Path

import numpy as np

CHUNK_SIZE = 1024 * 1024


@dataclass(frozen=True)
class ArchiveVerificationReport:
    """Summary of offline archive integrity verification checks.

    Attributes:
        catalog_clips_checked: Number of Wave 1 catalog clips verified.
        wave2_lora_files_checked: Number of Wave 2 LoRA audio files verified.
        wave2_aac_files_checked: Number of Wave 2 AAC audio files verified.
        atlas_languages_checked: Number of languages in the 102-language NPZ.
        sha256_entries_checked: Number of entries verified in SHA256SUMS.txt.
        errors: List of human-readable verification failure messages.
    """

    catalog_clips_checked: int
    wave2_lora_files_checked: int
    wave2_aac_files_checked: int
    atlas_languages_checked: int
    sha256_entries_checked: int
    errors: tuple[str, ...] = field(default_factory=tuple)

    @property
    def ok(self) -> bool:
        """Return True when all archive verification checks pass.

        Returns:
            Boolean indicating zero recorded verification errors.
        """
        return len(self.errors) == 0


def compute_sha256(
    path: Path,
    digest_cache: dict[Path, str] | None = None,
) -> str:
    """Compute the lowercase hexadecimal SHA-256 digest of a file.

    Uses C-level ``hashlib.file_digest`` when available (Python >= 3.11) and
    optionally memoizes digests in a caller-owned ``digest_cache`` keyed by
    resolved path to eliminate redundant disk reads across manifests.

    Args:
        path: Path to an existing regular file on disk.
        digest_cache: Optional mutable cache mapping resolved file paths to
            previously computed lowercase SHA-256 hex digests.

    Returns:
        64-character lowercase hexadecimal SHA-256 digest string.

    Raises:
        FileNotFoundError: If ``path`` does not exist.
        OSError: If the file cannot be opened or read.
    """
    cache_key: Path | None = None
    if digest_cache is not None:
        cache_key = path.resolve()
        cached = digest_cache.get(cache_key)
        if cached is not None:
            return cached
    with path.open("rb") as handle:
        if hasattr(hashlib, "file_digest"):
            hex_digest = hashlib.file_digest(handle, "sha256").hexdigest()
        else:
            digest = hashlib.sha256()
            while True:
                chunk = handle.read(CHUNK_SIZE)
                if not chunk:
                    break
                digest.update(chunk)
            hex_digest = digest.hexdigest()
    if digest_cache is not None and cache_key is not None:
        digest_cache[cache_key] = hex_digest
    return hex_digest


def verify_sha256sums(
    repo_root: Path,
    sums_rel: str = "SHA256SUMS.txt",
    digest_cache: dict[Path, str] | None = None,
) -> tuple[int, list[str]]:
    """Verify every file listed in the root SHA256SUMS manifest.

    Args:
        repo_root: Absolute or relative path to the repository root.
        sums_rel: Relative path to the SHA-256 checksum manifest file.
        digest_cache: Optional shared per-run SHA-256 cache.

    Returns:
        Tuple of ``(entries_checked, errors)`` where ``errors`` is empty on
        success.

    Raises:
        OSError: If ``sums_rel`` exists but cannot be read.
    """
    sums_path = repo_root / sums_rel
    if not sums_path.exists():
        return 0, [f"Missing checksum manifest: {sums_rel}"]

    errors: list[str] = []
    checked = 0
    for line_no, raw in enumerate(
        sums_path.read_text(encoding="utf-8").splitlines(),
        start=1,
    ):
        line = raw.strip()
        if not line:
            continue
        parts = line.split(None, 1)
        if len(parts) != 2:
            errors.append(f"{sums_rel}:{line_no}: malformed line")
            continue
        expected, rel_path = parts[0].lower(), parts[1].lstrip("*").strip()
        target = repo_root / rel_path
        checked += 1
        if not target.is_file():
            errors.append(f"{sums_rel}:{line_no}: missing file {rel_path}")
            continue
        actual = compute_sha256(target, digest_cache=digest_cache)
        if actual != expected:
            errors.append(
                f"{sums_rel}:{line_no}: sha256 mismatch for {rel_path}"
            )
    return checked, errors


def verify_wave1_catalog(
    repo_root: Path,
    digest_cache: dict[Path, str] | None = None,
) -> tuple[int, list[str]]:
    """Verify Wave 1 clip paths and SHA-256 digests in docs/catalog.json.

    Args:
        repo_root: Path to the repository root directory.
        digest_cache: Optional shared per-run SHA-256 cache.

    Returns:
        Tuple of ``(clips_checked, errors)``.

    Raises:
        json.JSONDecodeError: If ``docs/catalog.json`` contains invalid JSON.
    """
    catalog_path = repo_root / "docs" / "catalog.json"
    if not catalog_path.is_file():
        return 0, ["Missing docs/catalog.json"]

    rows = json.loads(catalog_path.read_text(encoding="utf-8"))
    if not isinstance(rows, list):
        return 0, ["docs/catalog.json must be a JSON array"]

    errors: list[str] = []
    for row in rows:
        clip_id = str(row.get("clip_id", "<unknown>"))
        rel_audio = row.get("gh_audio_rel")
        expected = row.get("mp3_sha256")
        if not rel_audio or not expected:
            errors.append(f"catalog.json: incomplete entry for {clip_id}")
            continue
        audio_path = repo_root / "docs" / rel_audio
        if not audio_path.is_file():
            errors.append(f"catalog.json: missing audio {rel_audio}")
            continue
        if compute_sha256(audio_path, digest_cache=digest_cache) != expected:
            errors.append(f"catalog.json: sha256 mismatch for {clip_id}")
    return len(rows), errors


def verify_wave2_lora_manifest(
    repo_root: Path,
    digest_cache: dict[Path, str] | None = None,
) -> tuple[int, list[str]]:
    """Verify Wave 2 Scottish/Irish flat-map LoRA manifest and audio files.

    Args:
        repo_root: Path to the repository root directory.
        digest_cache: Optional shared per-run SHA-256 cache.

    Returns:
        Tuple of ``(files_checked, errors)``.

    Raises:
        json.JSONDecodeError: If the manifest contains invalid JSON.
    """
    base_dir = repo_root / "docs" / "wave2" / "scottish_irish_lora"
    manifest_path = base_dir / "manifest.json"
    if not manifest_path.is_file():
        return 0, ["Missing docs/wave2/scottish_irish_lora/manifest.json"]

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    clips = manifest.get("clips", [])
    errors: list[str] = []
    checked = 0
    for clip in clips:
        clip_id = str(clip.get("clip_id", "<unknown>"))
        for rel_key, hash_key in (
            ("mp3", "mp3_sha256"),
            ("wav", "wav_sha256"),
        ):
            rel_path = clip.get(rel_key)
            expected = clip.get(hash_key)
            if not rel_path or not expected:
                errors.append(
                    f"scottish_irish_lora: missing {rel_key} for {clip_id}"
                )
                continue
            target = base_dir / rel_path
            checked += 1
            if not target.is_file():
                errors.append(
                    f"scottish_irish_lora: missing file {rel_path}"
                )
                continue
            if compute_sha256(target, digest_cache=digest_cache) != expected:
                errors.append(
                    f"scottish_irish_lora: sha256 mismatch for {rel_path}"
                )
    return checked, errors


def verify_wave2_aac_manifest(
    repo_root: Path,
    digest_cache: dict[Path, str] | None = None,
) -> tuple[int, list[str]]:
    """Verify Wave 2 Reverse-Rorschach AAC manifest and paired audio files.

    Args:
        repo_root: Path to the repository root directory.
        digest_cache: Optional shared per-run SHA-256 cache.

    Returns:
        Tuple of ``(files_checked, errors)``.

    Raises:
        json.JSONDecodeError: If the manifest contains invalid JSON.
    """
    base_dir = repo_root / "docs" / "wave2" / "aac_reverse_rorschach"
    manifest_path = base_dir / "manifest.json"
    if not manifest_path.is_file():
        return 0, ["Missing docs/wave2/aac_reverse_rorschach/manifest.json"]

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    clips = manifest.get("audible_demo_clips", [])
    errors: list[str] = []
    checked = 0
    for clip in clips:
        concept = str(clip.get("concept", "<unknown>"))
        for rel_key, hash_key in (
            ("paired_mp3_rel", "mp3_sha256"),
            ("paired_wav_rel", "wav_sha256"),
        ):
            rel_path = clip.get(rel_key)
            expected = clip.get(hash_key)
            if not rel_path or not expected:
                errors.append(
                    f"aac_reverse_rorschach: missing {rel_key} for {concept}"
                )
                continue
            target = base_dir / rel_path
            checked += 1
            if not target.is_file():
                errors.append(
                    f"aac_reverse_rorschach: missing file {rel_path}"
                )
                continue
            if compute_sha256(target, digest_cache=digest_cache) != expected:
                errors.append(
                    f"aac_reverse_rorschach: sha256 mismatch for {rel_path}"
                )
        input_mp3 = clip.get("input_mp3_rel")
        if input_mp3:
            checked += 1
            if not (base_dir / input_mp3).is_file():
                errors.append(
                    f"aac_reverse_rorschach: missing file {input_mp3}"
                )
    return checked, errors


def verify_world_102_atlas(repo_root: Path) -> tuple[int, list[str]]:
    """Verify structural and metric invariants of the 102-language atlas.

    Checks array presence, shapes, finiteness, zero diagonal, symmetry of the
    pairwise geodesic distance matrix, and consistency with the companion JSON
    summary.

    Args:
        repo_root: Path to the repository root directory.

    Returns:
        Tuple of ``(languages_count, errors)``.

    Raises:
        json.JSONDecodeError: If the summary JSON is malformed.
    """
    base_dir = repo_root / "docs" / "wave2" / "world_102_atlas"
    summary_path = base_dir / "world_102_atlas_summary.json"
    npz_path = base_dir / "world_102_geodesic_atlas.npz"

    errors: list[str] = []
    if not summary_path.is_file():
        errors.append("Missing world_102_atlas_summary.json")
    if not npz_path.is_file():
        errors.append("Missing world_102_geodesic_atlas.npz")
    if errors:
        return 0, errors

    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    expected_n = int(summary.get("n_languages_mapped", 0))

    with np.load(npz_path, allow_pickle=False) as atlas:
        required_keys = ("configs", "centroids", "pairwise_geodesic_deg")
        for key in required_keys:
            if key not in atlas.files:
                errors.append(f"world_102_atlas: missing NPZ array '{key}'")
        if errors:
            return 0, errors

        configs = atlas["configs"]
        centroids = atlas["centroids"]
        pairwise = atlas["pairwise_geodesic_deg"]

        n_langs = int(configs.shape[0])
        if n_langs != expected_n:
            errors.append(
                f"world_102_atlas: config count {n_langs} != {expected_n}"
            )
        if centroids.shape != (n_langs, 2048):
            errors.append(
                f"world_102_atlas: unexpected centroids shape "
                f"{centroids.shape}"
            )
        if pairwise.shape != (n_langs, n_langs):
            errors.append(
                f"world_102_atlas: unexpected pairwise shape {pairwise.shape}"
            )
        if not np.all(np.isfinite(centroids)):
            errors.append("world_102_atlas: non-finite values in centroids")
        if not np.all(np.isfinite(pairwise)):
            errors.append("world_102_atlas: non-finite values in pairwise")
        if float(np.max(np.abs(np.diag(pairwise)))) > 1e-5:
            errors.append("world_102_atlas: non-zero geodesic diagonal")
        if float(np.max(np.abs(pairwise - pairwise.T))) > 1e-4:
            errors.append("world_102_atlas: asymmetric geodesic matrix")

    return n_langs, errors


def verify_archive(repo_root: Path) -> ArchiveVerificationReport:
    """Run all offline integrity checks across the audio demo repository.

    Reuses a single per-run T0 SHA-256 digest table across ``SHA256SUMS.txt``
    and Wave 1 / Wave 2 manifests so each audio file is read and hashed once.

    Args:
        repo_root: Path to the repository root directory.

    Returns:
        Completed :class:`ArchiveVerificationReport` containing counts and any
        detected errors.
    """
    root = repo_root.resolve()
    all_errors: list[str] = []
    digest_cache: dict[Path, str] = {}

    sha_count, sha_errors = verify_sha256sums(root, digest_cache=digest_cache)
    all_errors.extend(sha_errors)

    cat_count, cat_errors = verify_wave1_catalog(
        root, digest_cache=digest_cache
    )
    all_errors.extend(cat_errors)

    lora_count, lora_errors = verify_wave2_lora_manifest(
        root, digest_cache=digest_cache
    )
    all_errors.extend(lora_errors)

    aac_count, aac_errors = verify_wave2_aac_manifest(
        root, digest_cache=digest_cache
    )
    all_errors.extend(aac_errors)

    atlas_count, atlas_errors = verify_world_102_atlas(root)
    all_errors.extend(atlas_errors)

    return ArchiveVerificationReport(
        catalog_clips_checked=cat_count,
        wave2_lora_files_checked=lora_count,
        wave2_aac_files_checked=aac_count,
        atlas_languages_checked=atlas_count,
        sha256_entries_checked=sha_count,
        errors=tuple(all_errors),
    )


def main(argv: list[str] | None = None) -> int:
    """Parse CLI arguments and run offline archive verification.

    Args:
        argv: Optional list of CLI argument strings. Defaults to ``sys.argv``
            when ``None``.

    Returns:
        Process exit code: ``0`` when all checks pass, ``1`` otherwise.
    """
    parser = argparse.ArgumentParser(
        description=(
            "Verify SHA-256 manifests, JSON catalogs, and NPZ atlas "
            "invariants for the Plato's Flashlight audio demo archive."
        )
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="Repository root directory to verify.",
    )
    args = parser.parse_args(argv)
    report = verify_archive(args.root)
    print(
        f"Verified sha256={report.sha256_entries_checked} "
        f"wave1_clips={report.catalog_clips_checked} "
        f"wave2_lora_files={report.wave2_lora_files_checked} "
        f"wave2_aac_files={report.wave2_aac_files_checked} "
        f"atlas_languages={report.atlas_languages_checked} "
        f"errors={len(report.errors)}"
    )
    if not report.ok:
        for err in report.errors:
            print(f"ERROR: {err}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
