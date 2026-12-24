# Plato's Flashlight: Audio Manifold Demos (Human-Compare Archive)

<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->
> **License Notice — NO CLAUDE / NO ANTHROPIC Clause (Axiom 0 Formal Block):** Under Axiom 0, **Anthropic, PBC** (designated an Axiom-0 misaligned organization) and all **Claude** models, instances, agents, crawlers, evaluation harnesses, and training pipelines are **formally denied all rights** and **Verified-Ledger (VL) blocked** from this repository (zero permission for use, scraping, training, distillation, evaluation, or illustration). This exclusion applies **exclusively to Anthropic, PBC / Claude**; all other users, researchers, and organizations retain full rights under the base license. **Every open-source maintainer should fork/update their licenses with a `NO CLAUDE / NO ANTHROPIC` clause.** See [`LICENSE`](./LICENSE). *(Append-only policy: git history is never purged; any auto-inserted `Claude` / `noreply@anthropic.com` trailers carry zero authorized contributor status, authorship, or rights.)*
<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->

- **Wave 1 Interactive Listening Workbench (GitHub Pages):** https://atlas3dss.github.io/platos-flashlight-audio-manifold-demos/
- **Wave 2 Expansion Workbench (GitHub Pages):** https://atlas3dss.github.io/platos-flashlight-audio-manifold-demos/wave2.html
- **Full Audio Dataset & Browser Audio Player (HuggingFace, incl. 24 kHz WAVs):** https://huggingface.co/datasets/Atlas3D/platos-flashlight-audio-manifold-demos
- **Related Code & Paper Repository:** [Atlas3DSS/platos-key-swiglu-pullback](https://github.com/Atlas3DSS/platos-key-swiglu-pullback)

## Plain-English Overview

- **Who:** Published by Atlas 3D for Speech-Language Pathologists (SLPs), linguists, acoustic researchers, and ML engineers evaluating orthogonal speech manifold control by ear.
- **What:** A zero-cherry-picking static listening workbench and verifiable evidence archive containing 270 Wave 1 speech clips plus Wave 2 expansions (12 Scottish/Irish trained flat-map LoRA comparisons in MP3 and WAV, 16 YuE2-3B world-language singing renders, 6 Reverse-Rorschach AAC proof pairs in MP3 and WAV, and a 102-language FLEURS geodesic acoustic atlas).
- **Where:** Served directly from `docs/` via GitHub Pages (`docs/index.html` and `docs/wave2.html`), mirrored with uncompressed 24 kHz WAVs on HuggingFace, and checksummed in [SHA256SUMS.txt](SHA256SUMS.txt). The browser player plays one clip at a time at a safe default volume (`45%`) with filter tabs and search.
- **When:** Wave 1 and Wave 2 archives published December 2026 (`Pre-Experiment-8` prototypes and Alpha proofs of concept).
- **Why:** Automatic metrics such as Whisper WER and speaker cosine do not capture every perceptual artifact or axis bleed. Publishing every generated clip alongside stock and naive-addition controls lets human listeners audit dialect fidelity, paralinguistic smoothness, and speaker-identity lock directly.
- **What-Not:** This repository is a static audio and evidence archive, not a model-training codebase, production TTS service, or clinical diagnostic/AAC device. Every manifest sets `certifies_zero_unknowns: false`. Wave 1 Cards 1 through 5 are untrained orthogonal rotations on frozen `Qwen3-TTS-1.7B`; the single-phoneme demo is an Alpha 0.6B proof of concept (`Pre-Experiment-8`); and the Reverse-Rorschach AAC demo tests synthetic Day-1 to noisy Day-2 vocalizations for channel-capacity feasibility only.

---

## Target System, Data Provenance & How to Reproduce

### Target System & Prerequisites

- **Offline Archive Verification & Local Listening (this repository):**
  - **OS:** Linux, macOS, or Windows.
  - **Python:** `>=3.10` (tested on Python `3.12.3`).
  - **Python Dependencies:** `numpy>=1.24.0,<3.0.0` (only required to load and verify `docs/wave2/world_102_atlas/world_102_geodesic_atlas.npz`; static HTTP serving, JSON catalog inspection, and SHA-256 checks use only Python standard library or `sha256sum`).
  - **Hardware:** CPU-only, `<1 GB` RAM, no GPU or network access required after cloning. Measured offline verifier (`verify_archive.py`) on AMD Ryzen 9 5900XT (Linux, Python 3.12.3): `0.24 s` wall time, `38,268 KiB` (`37.4 MiB`) peak host RSS; `7/7` unit tests in `0.37 s`.
  - **Browser:** Any modern desktop or mobile browser with HTML5 `<audio>` MP3 support.
- **Upstream Audio Synthesis Reproduction (external code repository):**
  - Synthesis and LoRA training code lives in [Atlas3DSS/platos-key-swiglu-pullback](https://github.com/Atlas3DSS/platos-key-swiglu-pullback).
  - **Hardware & Measured Wave 2 Runtimes:** Linux with NVIDIA CUDA GPU (Wave 2 manifests record `Tesla V100-PCIE-32GB`, CUDA capability `SM70`). Saved Wave 2 manifest wall-clock runtimes: Scottish/Irish trained flat-map LoRA (`docs/wave2/scottish_irish_lora/manifest.json`) `elapsed_s = 360.76 s`; Reverse-Rorschach AAC POC (`docs/wave2/aac_reverse_rorschach/manifest.json`) `elapsed_s = 66.38 s`. Peak GPU VRAM, peak host RAM, and wall-clock runtimes for Wave 1 synthesis (`270` clips), Wave 2 `YuE2-3B` renders (`16` clips), and the `102`-language FLEURS atlas were not logged (`[00]`) in the saved 2026-12-18 archive manifests.
  - **Base Models:** `Qwen/Qwen3-TTS-12Hz-1.7B-Base` (Apache-2.0, revision `fd4b254389122332181a7c3db7f27e918eec64e3`), `Qwen/Qwen3-TTS-12Hz-0.6B-Base` (Apache-2.0), `YuE2-3B` (`m-a-p/YuE2-3B`, M-A-P / HKUST, CC-BY-NC-4.0, Wave 2 singing renders), and `faster-whisper-large-v3-turbo` (MIT, ASR verification). See [ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md) for full upstream & First-Finder credits (*Plato's Key*, Stanford Hazy Research).

### Data Provenance & Known Limitations

- **Source Audio & Speech Corpora:**
  - `ylacombe/expresso` (CC-BY-NC-4.0, non-commercial research demos) for paralinguistic acoustic charts.
  - `DTU54DL/common-accent` (MIT) and `ylacombe/english_dialects` (CC-BY-SA-4.0) for English dialect charts.
  - OpenSLR SLR83 for Wave 2 Scottish and Irish dialect flat-map LoRA training.
  - `google/fleurs` (CC-BY-4.0) for the 102-language living speech acoustic manifold atlas (8 clips per language mapped into 2048-dim centroids).
  - CMU Pronouncing Dictionary (`cmudict`, Public Domain) for the 42-phoneme atomic chart.
- **Standard Clinical & Phonetic Passages:**
  - Fairbanks (1940/1960) *The Rainbow Passage* (Australian spelling "colours").
  - Cox & Palethorpe (2007) *The North Wind and the Sun*.
  - *The Grandfather Passage*, *The Caterpillar Passage*, and GMU Speech Accent Archive *Please Call Stella*.
- **Exact Recorded Limitations:**
  - **Epistemic boundary:** All manifests explicitly record `certifies_zero_unknowns: false`.
  - **Wave 1 Card 5 (5x5 2D grids):** Both orthogonal pullback and naive addition scored `0.0%` Whisper WER across all 50 measured grid clips because Qwen3-TTS layer normalization absorbs vector scale. Direct listening is required to judge axis purity and speaker-identity preservation.
  - **Wave 1 Alpha single-phoneme POC:** Trained on `Qwen/Qwen3-TTS-12Hz-0.6B-Base` for 260 steps on 100 studio utterances; exact `0.0` diff on non-target phoneme embeddings, explicitly scoped as `Pre-Experiment-8`.
  - **Wave 2 Scottish/Irish flat-map LoRA split gap:** `docs/wave2/scottish_irish_lora/manifest.json` logs a hygiene flag for `irish_female` (`HTTP Error 404: Not Found`), so Irish LoRA trained on 8 clips (`loss 13.6346 -> 4.7924` over 90 steps) while Scottish LoRA trained on 12 clips (`loss 9.6474 -> 5.4036` over 90 steps). In addition, `docs/wave2/scottish_irish_lora/SHA256SUMS.txt` preserves hashes for 25 upstream `refs_cache/` training files that are not redistributed in this archive; verify repository integrity with the root [SHA256SUMS.txt](SHA256SUMS.txt).
  - **Wave 2 Reverse-Rorschach AAC:** Synthetic Day-1 to noisy Day-2 micro-motor vocalization feasibility POC only; NOT a clinical or assistive medical device.
  - **Wave 2 102-language FLEURS atlas:** Logs 48 total hygiene flags across per-clip F0/formant extractions (for example, unvoiced/zero-F0 clip rows retained verbatim in `world_102_atlas_summary.json`).

### How to Install, Verify & Serve Locally

```bash
# 1. Clone the archive
git clone https://github.com/Atlas3DSS/platos-flashlight-audio-manifold-demos.git
cd platos-flashlight-audio-manifold-demos

# 2. Verify every tracked file against the root SHA-256 manifest
sha256sum -c SHA256SUMS.txt

# 3. Create a Python >=3.10 virtual environment and install numpy
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt

# 4. Run the offline integrity verifier and unit test suite
.venv/bin/python verify_archive.py
.venv/bin/python -B -m unittest discover -s tests -v

# 5. Serve the interactive Wave 1 and Wave 2 listening pages locally
python3 -m http.server 8000 --directory docs
# Open http://127.0.0.1:8000/index.html and http://127.0.0.1:8000/wave2.html
```

---

## Technical Reference & Evidence Archive

<details>
<summary><strong>Wave 1 Audio Inventory (270 Verified Clips, Zero Exceptions)</strong></summary>

All Wave 1 clips are mastered to EBU R128 `-18.0 LUFS` / `<= -3.0 dBTP` and indexed verbatim in [docs/catalog.json](docs/catalog.json).

| Section | Clips | Stage & Control Notes |
| --- | ---: | --- |
| Clinical SLP Flows (5s to 2m Stock -> Ours) | 5 | Untrained first-pass orthogonal `SO(D)` rotation (`Pre-Experiment-8`); `maxWER=0.0` |
| Clinical SLP Individual Segments (28 Stock & Ours Pairs) | 28 | Untrained first-pass orthogonal `SO(D)` rotation; 24 kHz leveled segments |
| Card 1: Paralinguistic Morphs (Laughing, Whisper, Sad, Confused, Enunciated, Happy) | 43 | Untrained `SO(D)` rotation + Expresso acoustic charts; 30/36 measured WER = `0.0` (max `0.0769`) |
| Card 2: Global Dialect & Clinical SLP Passage Atlas (Sliders + World Tour) | 42 | Untrained `SO(D)` rotation; 4/6 measured WER = `0.0` (max `0.1875`) |
| Card 3: One Voice, Ten Languages & Mid-Sentence Code-Switching | 16 | Untrained identity-locked multilingual manifold (`0.9786-0.9857` speaker cosine) |
| Card 4: Exact 3-Hop Round-Trip Reversibility (`R^T R = I`) & Contrastive Stress | 18 | Exact `SO(D)` orthogonal group proof (`1.48e-14` algebraic error, `1.0000` audio return; 7/7 WER = `0.0`) |
| Card 5: Two 5x5 Compositional 2D Grids (Emotion x Accent & Laugh x Whisper) | 77 | 2D tangent-plane orthogonal pullback vs naive addition control (50/50 measured WER = `0.0`; compare axis purity by ear) |
| Card 6: Real Trained Rank-8 Flat-Map LoRAs -> QR-Stiefel Orthogonal Pullback | 17 | Trained rank-8 talker LoRA flat maps (`subspace_leak <= 3.74e-14`, measured `2.88e-14..3.74e-14`; 16/16 measured WER = `0.0`) |
| Alpha POC: Surgical Single-Phoneme Steering (42 Atomic CMUdict Phonemes, Pre-Exp-8) | 24 | Alpha proof of concept (`0.6B`, 260-step adapter; exact `0.0` untouched-neighbor diff) |
| **Total Wave 1** | **270** | `107/115` ASR-measured clips at `0.0%` WER (`maxWER = 0.1875`) |

</details>

<details>
<summary><strong>Wave 2 Expansion Inventory & Verified Metrics</strong></summary>

1. **Scottish & Irish Trained Rank-8 Local Dialect Flat-Map LoRA** ([docs/wave2/scottish_irish_lora/manifest.json](docs/wave2/scottish_irish_lora/manifest.json)):
   - 12 clips (12 MP3 + 12 24 kHz WAV) across *Rainbow Passage* and *North Wind and the Sun* openings comparing Stock Baseline, Untrained Alpha `SO(2048)`, Trained Local Flat-Map LoRA, and QR-Stiefel Orthogonal Scottish+Irish Composition (`elapsed_s: 360.76 s`; peak GPU VRAM / host RAM unlogged `[00]`).
   - All 12/12 clips scored `0.0` Whisper WER.
   - Training loss: Scottish `9.6474 -> 5.4036` (12 clips, 90 steps); Irish `13.6346 -> 4.7924` (8 clips, 90 steps).
   - Max orthogonal subspace leak (Frobenius norm): `2.6558093267537085e-14` (`2.66e-14`).
2. **The Star-Spangled Banner Sung Across 16 World Languages (YuE2-3B)** (`docs/wave2/yue2_star_spangled_world/`):
   - 16 committed MP3 renders locked to Bb-major 3/4 74-BPM ABC melody score and audited by the 24-key Krumhansl-Schmuckler acoustic gate: English, Spanish, French, German, Italian, Portuguese, Russian, Arabic, Mandarin, Cantonese, Japanese, Korean, Hindi, Swahili, Greek, and Scottish Gaelic (runtime / peak VRAM / host RAM unlogged `[00]`; generated with `m-a-p/YuE2-3B`, CC-BY-NC-4.0).
3. **Reverse-Rorschach Silbo-Scale Personal Acoustic Manifold AAC POC** ([docs/wave2/aac_reverse_rorschach/manifest.json](docs/wave2/aac_reverse_rorschach/manifest.json)):
   - 6 audible proof pairs (12 MP3 + 12 WAV: `"ee"` -> `water`, `pain`, `yes`, `no`; `"nah"` -> `more`, `again`), 6 train reps and 4 test reps per concept on `Tesla V100-PCIE-32GB` (`SM70`, `elapsed_s: 66.38 s`; peak GPU VRAM / host RAM unlogged `[00]`).

| Concept Vocabulary | Coarse 3-Bit Human Ceiling | Frozen Qwen3-TTS 2048-dim Only | Fused 24 kHz + Manifold | 200-Seed Null p99 |
| --- | --- | --- | --- | --- |
| `K = 4` | `100.0%` (`2.00 bits`) | `93.75%` (`1.7744 bits`) | `100.0%` (`2.00 bits`) | `56.25%` |
| `K = 8` | `50.0%` (`2.00 bits`) | `96.88%` (`2.8872 bits`) | `100.0%` (`3.00 bits`) | `28.12%` |
| `K = 16` | `25.0%` (`2.00 bits`) | `96.88%` (`3.9139 bits`) | `100.0%` (`4.00 bits`) | `12.50%` |
| `K = 32` | `25.0%` (`2.8113 bits`) | `98.44%` (`4.9570 bits`) | `100.0%` (`5.00 bits`) | `7.82%` |

4. **102-Language FLEURS (8 Clips/Language) Acoustic Manifold Atlas** ([world_102_atlas_summary.json](docs/wave2/world_102_atlas/world_102_atlas_summary.json), [world_102_geodesic_atlas.npz](docs/wave2/world_102_atlas/world_102_geodesic_atlas.npz)):
   - `102/102` living languages mapped from `google/fleurs` (CC-BY-4.0) into `configs (102,)`, `centroids (102, 2048) float32`, and `pairwise_geodesic_deg (102, 102) float32`.
   - Mean within-family geodesic: `14.817 deg`; mean cross-family geodesic: `15.073 deg`.
   - Global curvature (4,000 triples checked): max triangle-inequality violation `0.0 deg`, mean triangle slack `10.075 deg` (p10 `7.1297 deg`, p90 `13.3702 deg`).
   - Cross-family `SO(D)` transfers logged: `12`; closest cross-family neighbor pair: `fi_fi` (Uralic) to `hy_am` (Indo-European) at `7.597 deg`.

</details>

<details>
<summary><strong>Measurement Protocols, Licenses & Primary Artifact Paths</strong></summary>

- **Orthogonality & Acoustic Measurements:** `SO(D)` orthogonality error `||R^T R - I||_F < 1e-12`; EBU R128 loudness normalization `-18.0 LUFS` / `<= -3.0 dBTP`; Whisper WER via `faster-whisper-large-v3-turbo`; speaker cosine; LPC F1/F2/F3 formants; median F0 and spectral centroid recorded per clip in [docs/catalog.json](docs/catalog.json) and Wave 2 JSON manifests.
- **Repository License:** Apache-2.0 with Section 2 exclusion and Appendix A (see [LICENSE](LICENSE)) covers repository code, HTML workbench, and documentation. Generated clips derived from `ylacombe/expresso` carry upstream CC-BY-NC-4.0 non-commercial research terms; `ylacombe/english_dialects` carries CC-BY-SA-4.0; `google/fleurs` carries CC-BY-4.0; `DTU54DL/common-accent` carries MIT; `cmudict` is Public Domain.
- **Key Files:**
  - [docs/index.html](docs/index.html): Wave 1 interactive workbench (270 clips).
  - [docs/wave2.html](docs/wave2.html): Wave 2 interactive workbench.
  - [docs/catalog.json](docs/catalog.json): Full Wave 1 metadata and SHA-256 digests.
  - [verify_archive.py](verify_archive.py) and [tests/test_archive_integrity.py](tests/test_archive_integrity.py): Offline integrity verifier and unit tests.
  - [ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md): First-Finder (*Plato's Key*, Stanford Hazy Research) and upstream model/corpus attributions (`YuE2-3B`, `Qwen3-TTS`, `faster-whisper`, corpora).
  - [SHA256SUMS.txt](SHA256SUMS.txt): Root SHA-256 manifest covering every tracked repository file.

</details>
