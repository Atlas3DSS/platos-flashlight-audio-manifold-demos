# Acknowledgements & Upstream Provenance

## First-Finder Method Attribution

- **Plato's Key Framework & Naming Lineage:** The *Plato's Key* framework and naming lineage referenced by *Plato's Flashlight* originate with **Stanford Hazy Research** — **Vivien Cheng, Jerry Liu, Morris Yau, and Chris Ré (2026)** (*Plato's Key*). All First-Finder credit for the *Plato's Key* method and terminology belongs to Stanford Hazy Research.

## Upstream Models & Licenses

- **Qwen3-TTS (`Qwen/Qwen3-TTS-12Hz-1.7B-Base`, `Qwen/Qwen3-TTS-12Hz-0.6B-Base`):** Alibaba Qwen Team — **Apache-2.0**.
- **YuE2-3B (`m-a-p/YuE2-3B`):** Multimodal Art Projection (**M-A-P**) research collective, **HKUST** (Hong Kong University of Science and Technology), and collaborating institutions — model weights licensed under **CC-BY-NC-4.0** (non-commercial research license with upstream individual-creator provisions; see `m-a-p/YuE2-3B` model card for exact terms). Used to render the 16 Wave 2 singing clips under `docs/wave2/yue2_star_spangled_world/`.
- **faster-whisper (`faster-whisper-large-v3-turbo`):** SYSTRAN / OpenAI Whisper lineage — **MIT** (used for ASR WER verification).

## Upstream Audio & Phonetic Corpora

- **`ylacombe/expresso`:** **CC-BY-NC-4.0** (non-commercial research demos; paralinguistic acoustic charts).
- **`DTU54DL/common-accent`:** **MIT** (English dialect charts).
- **`ylacombe/english_dialects`:** **CC-BY-SA-4.0** (English dialect charts).
- **OpenSLR SLR83:** Open-licensed English dialect speech corpus (Wave 2 Scottish and Irish LoRA training).
- **`google/fleurs`:** **CC-BY-4.0** (102-language FLEURS acoustic manifold atlas, 8 clips per language).
- **CMU Pronouncing Dictionary (`cmudict`):** Public Domain (42-phoneme atomic chart).
- **Standard Clinical & Phonetic Passages:** Fairbanks (1940/1960) *The Rainbow Passage*, Cox & Palethorpe (2007) *The North Wind and the Sun*, *The Grandfather Passage*, *The Caterpillar Passage*, and GMU Speech Accent Archive *Please Call Stella*.

## Repository License Note

Repository verification code, HTML workbenches, and documentation are released under **Apache-2.0** with the Axiom-0 / `MITNC-1.0` Section 2 exclusion and Appendix A (see [`LICENSE`](LICENSE)). Upstream model and dataset licenses above govern their respective derived audio artifacts.
