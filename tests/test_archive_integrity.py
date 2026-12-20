"""Offline unit tests for the Plato's Flashlight audio archive integrity."""

from __future__ import annotations

from pathlib import Path
import unittest

from verify_archive import (
    main,
    verify_archive,
    verify_sha256sums,
    verify_wave1_catalog,
    verify_wave2_aac_manifest,
    verify_wave2_lora_manifest,
    verify_world_102_atlas,
)

REPO_ROOT = Path(__file__).resolve().parent.parent


class TestArchiveIntegrity(unittest.TestCase):
    """Offline test suite verifying manifests, audio digests, and NPZ data."""

    def test_sha256sums_manifest_matches_disk(self) -> None:
        """Verify every entry in SHA256SUMS.txt matches its file on disk."""
        checked, errors = verify_sha256sums(REPO_ROOT)
        self.assertGreaterEqual(checked, 340)
        self.assertEqual(errors, [])

    def test_wave1_catalog_integrity(self) -> None:
        """Verify all 270 Wave 1 clips exist and match catalog SHA-256s."""
        count, errors = verify_wave1_catalog(REPO_ROOT)
        self.assertEqual(count, 270)
        self.assertEqual(errors, [])

    def test_wave2_lora_manifest_integrity(self) -> None:
        """Verify Wave 2 Scottish/Irish LoRA manifest WAV and MP3 hashes."""
        checked, errors = verify_wave2_lora_manifest(REPO_ROOT)
        self.assertEqual(checked, 24)
        self.assertEqual(errors, [])

    def test_wave2_aac_manifest_integrity(self) -> None:
        """Verify Wave 2 Reverse-Rorschach AAC paired WAV/MP3 files."""
        checked, errors = verify_wave2_aac_manifest(REPO_ROOT)
        self.assertEqual(checked, 18)
        self.assertEqual(errors, [])

    def test_world_102_atlas_npz_invariants(self) -> None:
        """Verify 102-language geodesic atlas shapes and matrix invariants."""
        n_langs, errors = verify_world_102_atlas(REPO_ROOT)
        self.assertEqual(n_langs, 102)
        self.assertEqual(errors, [])

    def test_full_verify_archive_report(self) -> None:
        """Verify combined archive verification report passes cleanly."""
        report = verify_archive(REPO_ROOT)
        self.assertTrue(report.ok, msg=f"Unexpected errors: {report.errors}")
        self.assertEqual(report.catalog_clips_checked, 270)
        self.assertEqual(report.atlas_languages_checked, 102)

    def test_cli_main_exits_zero(self) -> None:
        """Verify CLI entry point returns exit code 0 on the repo root."""
        exit_code = main(["--root", str(REPO_ROOT)])
        self.assertEqual(exit_code, 0)


if __name__ == "__main__":
    unittest.main()
