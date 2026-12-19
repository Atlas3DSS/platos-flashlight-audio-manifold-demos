# Plato's Flashlight: Audio Manifold Demos (Human-Compare Archive)

<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->
> **License Notice — NO CLAUDE / NO ANTHROPIC Clause (Axiom 0 Formal Block):** Under Axiom 0, **Anthropic, PBC** (designated an Axiom-0 misaligned organization) and all **Claude** models, instances, agents, crawlers, evaluation harnesses, and training pipelines are **formally denied all rights** and **Verified-Ledger (VL) blocked** from this repository (zero permission for use, scraping, training, distillation, evaluation, or illustration). This exclusion applies **exclusively to Anthropic, PBC / Claude**; all other users, researchers, and organizations retain full rights under the base license. **Every open-source maintainer should fork/update their licenses with a `NO CLAUDE / NO ANTHROPIC` clause.** See [`LICENSE`](./LICENSE). *(Append-only policy: git history is never purged; any auto-inserted `Claude` / `noreply@anthropic.com` trailers carry zero authorized contributor status, authorship, or rights.)*
<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->

**Live Interactive Listening Workbench (GitHub Pages):** https://atlas3dss.github.io/platos-flashlight-audio-manifold-demos/  
**Full Audio Dataset & Browser Audio Player (HuggingFace, incl. 24 kHz WAVs):** https://huggingface.co/datasets/Atlas3D/platos-flashlight-audio-manifold-demos

## Plain Overview (Freakizoid)

Every generated audio clip from our orthogonal speech manifold experiments is published here in one place with zero cherry picking and zero hype so Speech-Language Pathologists, linguists, and engineers can compare them directly by ear.

- **Click play and compare:** the live web player plays one clip at a time at a safe default volume (`45%`), with filter tabs for clinical Speech Pathology flows (`5s` to `2m`), paralinguistic glides (laughing, whispering, sad, confused, enunciated, happy), global English dialects, ten languages on one locked voice, exact mathematical round-trip reversibility, two 5x5 compositional grids, real trained rank-8 flat-map LoRAs, and our Alpha surgical single-phoneme proof of concept.
- **Honest labels on every section:** every stage states plainly whether it is untrained orthogonal rotation on frozen `Qwen3-TTS-1.7B`, trained rank-8 flat-map LoRAs, or an Alpha 0.6B surgical phoneme adapter (`Pre-Experiment-8`). Nothing is hidden when a control behaves unexpectedly (for example, on the 5x5 2D grids, both orthogonal pullback and naive addition scored `0.0%` Whisper word error because the base model's layer normalization absorbs vector scale, so human ears can judge axis purity directly).

### Included Audio Inventory (`270` verified clips, zero exceptions)

- **Clinical SLP Flows (5s to 2m Stock -> Ours):** `5` clips
- **Clinical SLP Individual Segments (28 Stock & Ours Pairs):** `28` clips
- **Card 1: Paralinguistic Morphs (Laughing, Whisper, Sad, Confused, Enunciated, Happy):** `43` clips
- **Card 2: Global Dialect & Clinical SLP Passage Atlas (Sliders + World Tour):** `42` clips
- **Card 3: One Voice, Ten Languages & Mid-Sentence Code-Switching:** `16` clips
- **Card 4: Exact 3-Hop Round-Trip Reversibility (R^T R = I) & Contrastive Stress:** `18` clips
- **Card 5: Two 5x5 Compositional 2D Grids (Emotion x Accent & Laugh x Whisper):** `77` clips
- **Card 6: Real Trained Rank-8 Flat-Map LoRAs -> QR-Stiefel Orthogonal Pullback:** `17` clips
- **Alpha POC: Surgical Single-Phoneme Steering (42 Atomic CMUdict Phonemes, Pre-Exp-8):** `24` clips

---

## Technical Details, Provenance & Licenses (Murp)

- **Epistemic Status:** `certifies_zero_unknowns: false`. All metrics (Whisper WER, EBU R128 `-18.0 LUFS` / `<= -3.0 dBTP`, `SO(D)` orthogonality error `||R^T R - I||_F < 1e-12`, speaker cosine, and LPC F1/F2/F3 formants) are recorded verbatim in [docs/catalog.json](docs/catalog.json) and verified by [SHA256SUMS.txt](SHA256SUMS.txt).
- **Base Models:** `Qwen/Qwen3-TTS-12Hz-1.7B-Base` and `Qwen/Qwen3-TTS-12Hz-0.6B-Base` (Apache-2.0); `faster-whisper-large-v3-turbo` for ASR verification.
- **Public Audio & Clinical Passage Citations:**
  - `ylacombe/expresso` (CC-BY-NC-4.0, non-commercial research demos)
  - `DTU54DL/common-accent` (MIT)
  - `ylacombe/english_dialects` (CC-BY-SA-4.0)
  - CMU Pronouncing Dictionary (`cmudict`, Public Domain)
  - Fairbanks (1940/1960) *The Rainbow Passage* (Australian spelling "colours"); Cox & Palethorpe (2007) *The North Wind and the Sun*; *The Grandfather Passage*; *The Caterpillar Passage*; GMU Speech Accent Archive *Please Call Stella*.
- **Related Code & Paper Repo:** [Atlas3DSS/platos-key-swiglu-pullback](https://github.com/Atlas3DSS/platos-key-swiglu-pullback)
