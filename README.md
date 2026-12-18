# Plato's Flashlight: Audio Manifold Demos (Human-Compare Archive)

**Live Wave 1 Listening Workbench (270 Clips, GitHub Pages):** https://atlas3dss.github.io/platos-flashlight-audio-manifold-demos/  
**Live Wave 2 Expansion (Trained LoRAs, 16 YuE2 World Songs, AAC POC, 102-Language Atlas):** https://atlas3dss.github.io/platos-flashlight-audio-manifold-demos/wave2.html  
**Full Audio Dataset & Browser Audio Player (HuggingFace, incl. 24 kHz WAVs):** https://huggingface.co/datasets/Atlas3D/platos-flashlight-audio-manifold-demos

---

## Plain Overview

Every generated audio clip from our orthogonal speech manifold experiments is published here with zero cherry picking and zero hype so Speech-Language Pathologists, linguists, and engineers can compare them directly by ear.

### 1. Wave 1 Speech Pathology & Manifold Workbench (`270` MP3 Clips)

- **What breaks without it:** Curated demo clips hide control failures and make it impossible for clinicians or engineers to hear whether steering actually separates accent, emotion, and phoneme axes.
- **What it does:** Serves all `270` verified Wave 1 clips in a single local-safe player (`45%` default volume) spanning clinical SLP passages (`5s` to `2m`), paralinguistic morphs, global English dialects, ten languages on one locked voice, 3-hop reversibility, two 5x5 grids, trained rank-8 flat-map LoRAs, and Alpha single-phoneme steering (`Pre-Experiment-8`).
- **How to use it:** Open [docs/index.html](docs/index.html) (or the GitHub Pages URL above), filter by card or stage, and compare stock controls against steered outputs directly.

### 2. Wave 2 Expansion (`40` MP3 + `24` WAV Clips + `102`-Language Geodesic Atlas)

- **What breaks without it:** Untrained zero-shot rotations underperform on sharp regional accents, single-language tests miss cross-family speech geometry, and coarse 3-bit vocal categories bottleneck assistive communication.
- **What it does:** Adds side-by-side Scottish and Irish trained rank-8 flat-map LoRAs with QR-Stiefel orthogonal composition, `16` YuE2-3B *Star-Spangled Banner* world-language renders audited by a 24-key acoustic gate, a synthetic Reverse-Rorschach AAC feasibility proof of concept (`NOT A CLINICAL DEVICE`), and a 102-language `google/fleurs` living-speech geodesic atlas.
- **How to use it:** Open [docs/wave2.html](docs/wave2.html) (or `wave2.html` on GitHub Pages) to play every clip or download [docs/wave2/world_102_atlas/world_102_atlas_summary.json](docs/wave2/world_102_atlas/world_102_atlas_summary.json) and `world_102_geodesic_atlas.npz`.

### 3. Honest Stage & Failure Labels

- **What breaks without it:** Mixing untrained frozen-model geometry, trained LoRAs, and early feasibility proofs hides which gains come from training vs base-model normalization.
- **What it does:** Labels every section with its exact model stage and logs unexpected control outcomes verbatim (for example, on the Wave 1 5x5 grids, both orthogonal pullback and naive addition scored `0.0%` Whisper WER because layer normalization absorbs vector scale, leaving axis purity to human listening).
- **How to use it:** Check the `stage`, `wer`, `lufs`, and `metrics_note` fields in [docs/catalog.json](docs/catalog.json) and the Wave 2 manifests below.

### Opt-In Integration Hooks

All published audio, catalogs, HTML workbenches, and NumPy atlases are standard static files with zero vendor lock-in:

- **Standalone local verification:** Run `sha256sum -c SHA256SUMS.txt` or load `docs/catalog.json` and `docs/wave2/world_102_atlas/world_102_geodesic_atlas.npz` directly in Python or NumPy.
- **Optional local inference (`atlas-ingine`):** Users running local inference or `Plato's Key` adapters can pair these workflows with [`Atlas3DSS/atlas-ingine`](https://github.com/Atlas3DSS/atlas-ingine) (Apache-2.0 native C++/CUDA server with `Verified Ledger` collars); standalone and not required to play or verify this archive.
- **Optional omni-modal decision and verification tools (`omni`):** Users building local audio/text audit or custody pipelines can inspect [`Atlas3DSS/atlas-decision-966`](https://github.com/Atlas3DSS/atlas-decision-966) (omni-modal local decision cartridge and Whisper audio-span verifiers) and [`Atlas3DSS/atlas-omni-wallet`](https://github.com/Atlas3DSS/atlas-omni-wallet) (stateful authorization verification suite); modular and opt-in with zero forced workflow.
- **Related Code & Paper Repo:** [`Atlas3DSS/platos-key-swiglu-pullback`](https://github.com/Atlas3DSS/platos-key-swiglu-pullback) and [`Atlas3DSS/ancient-script-and-voice-manifold-open-log`](https://github.com/Atlas3DSS/ancient-script-and-voice-manifold-open-log).

---

## Technical Details, Verification & Provenance

- **Epistemic Status:** `certifies_zero_unknowns: false`.
- **Total Published Audio Files on Disk:** `310` MP3 files (`270` Wave 1 + `40` Wave 2) and `24` Wave 2 WAV files (`334` audio files total across `343` root-hashed files in [SHA256SUMS.txt](SHA256SUMS.txt)).

### Wave 1 Inventory (`270` verified MP3 clips in [docs/catalog.json](docs/catalog.json))

| Section (`catalog.json`) | Clips | Scope |
|---|---:|---|
| `slp_clinical_flows` | `5` | Clinical SLP flows (`5s`, `10s`, `15s`, `60s`, `120s`, Stock to Ours) |
| `slp_clinical_segments` | `28` | Individual clinical SLP segments (Stock & Ours pairs) |
| `c1_paralinguistic` | `43` | Card 1: Paralinguistic morphs (laughing, whisper, sad, confused, enunciated, happy) |
| `c2_dialects` | `42` | Card 2: Global dialect & clinical SLP passage atlas (sliders + world tour) |
| `c3_multilingual` | `16` | Card 3: One voice, ten languages & mid-sentence code-switching |
| `c4_reversibility_slp` | `18` | Card 4: Exact 3-hop round-trip reversibility (`R^T R = I`) & contrastive stress |
| `c5_grid_2d` | `77` | Card 5: Two 5x5 compositional 2D grids (Emotion x Accent & Laugh x Whisper) |
| `c6_trained_lora` | `17` | Card 6: Real trained rank-8 flat-map LoRAs with QR-Stiefel orthogonal pullback |
| `alpha_phoneme_poc` | `24` | Alpha POC: Surgical single-phoneme steering (`42` atomic CMUdict phonemes, `Pre-Exp-8`) |

Metrics logged in [docs/catalog.json](docs/catalog.json): Whisper WER, EBU R128 (`-18.0 LUFS` / `<= -3.0 dBTP`), `SO(D)` orthogonality error (`||R^T R - I||_F < 1e-12`), speaker cosine, and LPC F1/F2/F3 formants.

### Wave 2 Inventory ([docs/wave2.html](docs/wave2.html))

| Module | Artifacts on Disk | Measured S=0 Outputs |
|---|---|---|
| Scottish & Irish Trained Rank-8 Local Dialect Flat-Map LoRA ([Manifest](docs/wave2/scottish_irish_lora/manifest.json)) | `12` MP3 + `12` WAV clips (`rainbow_opening` & `northwind_opening` x 6 modes) | Scottish loss `9.6474 -> 5.4036` (`90` steps, `12` clips); Irish loss `13.6346 -> 4.7924` (`90` steps, `8` clips); QR-Stiefel max orthogonal subspace leak `2.6558e-14`; all `12` clips `WER = 0.0` |
| YuE2-3B *Star-Spangled Banner* World Languages (`docs/wave2/yue2_star_spangled_world/`) | `16` MP3 songs (English, Spanish, French, German, Italian, Portuguese, Russian, Arabic, Mandarin, Cantonese, Japanese, Korean, Hindi, Swahili, Greek, Scottish Gaelic) | Bb major `3/4` `74 BPM` score; audited by 24-key Krumhansl-Schmuckler acoustic gate (`COMMITTED`) |
| Reverse-Rorschach Silbo-Scale Personal Acoustic Manifold AAC POC ([Manifest](docs/wave2/aac_reverse_rorschach/manifest.json)) | `6` concept proof pairs (`12` MP3 + `12` WAV input/paired files) | `FEASIBILITY POC ONLY (NOT A CLINICAL DEVICE)`; fused 24 kHz + manifold `100.0%` at `K=4/8/16/32` (`2.00/3.00/4.00/5.00` bits) vs coarse 3-bit ceiling `25.0%` (`2.8113` bits) at `K=32` and 200-seed null p99 `7.82%` |
| 102-Language Living Speech Acoustic Manifold Atlas ([Summary JSON](docs/wave2/world_102_atlas/world_102_atlas_summary.json)) | `world_102_atlas_summary.json` + `world_102_geodesic_atlas.npz` | `102/102` `google/fleurs` languages mapped; mean within-family `14.817 deg`; mean cross-family `15.073 deg`; max triangle-inequality violation `0.0 deg` across `4000` checked triples |

### Reproducible Integrity Verification

Verify all `343` published files from the repository root:

```sh
sha256sum -c SHA256SUMS.txt
```

Sub-manifest note: `docs/wave2/aac_reverse_rorschach/SHA256SUMS.txt` (`25/25`) and `docs/wave2/world_102_atlas/SHA256SUMS.txt` (`2/2`) pass completely inside their directories. `docs/wave2/scottish_irish_lora/SHA256SUMS.txt` verifies `25/25` published files (`manifest.json`, `12` MP3, `12` WAV) and retains `25` additional hashes for upstream `refs_cache/*/*.wav` training references that are not bundled in this git repository.

### Base Models & Dataset Citations

- **Base Models:** `Qwen/Qwen3-TTS-12Hz-1.7B-Base`, `Qwen/Qwen3-TTS-12Hz-0.6B-Base` (Apache-2.0), `YuE2-3B` (Wave 2 singing renders), and `faster-whisper-large-v3-turbo` (ASR verification).
- **Public Audio & Clinical Passage Citations:**
  - `ylacombe/expresso` (CC-BY-NC-4.0, non-commercial research demos)
  - `DTU54DL/common-accent` (MIT)
  - `ylacombe/english_dialects` (CC-BY-SA-4.0)
  - `OpenSLR SLR83` (Wave 2 Scottish & Irish dialect LoRA references)
  - `google/fleurs` (CC-BY-4.0, Wave 2 102-language geodesic atlas)
  - CMU Pronouncing Dictionary (`cmudict`, Public Domain)
  - Fairbanks (1940/1960) *The Rainbow Passage* (Australian spelling "colours"); Cox & Palethorpe (2007) *The North Wind and the Sun*; *The Grandfather Passage*; *The Caterpillar Passage*; GMU Speech Accent Archive *Please Call Stella*.
- **License:** [LICENSE](LICENSE)
