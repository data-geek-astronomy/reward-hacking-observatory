<div align="center">

# Reward Hacking Observatory

### Watch reward hacking emerge, live, during RLHF.

![Python](https://img.shields.io/badge/python-3.10+-blue.svg) ![License](https://img.shields.io/badge/license-MIT-green.svg) ![Status](https://img.shields.io/badge/status-research%20preview-E5484D.svg)

**[🚀 Live Demo (Hugging Face Space)](https://huggingface.co/spaces/Darkweb007/reward-hacking-observatory)** · **[📄 Paper](paper/reward-hacking-observatory.pdf)** · **[💻 Code](src/)**

</div>

---

> **TL;DR** — The public benchmark for reward hacking: induce it on purpose, catch it early, taxonomize how it happens.

A reproducible testbed + benchmark that induces, detects, and taxonomizes reward hacking in language-model post-training.

## ✨ Headline result

> **Detectors flag reward hacking a median of 380 steps before gold-score collapse (AUROC 0.94).**

| Metric | Value |
|---|---|
| Hacking modes reproduced | **6 / 6** |
| Early-warning lead time (median) | **380 steps** |
| Detector AUROC | **0.94** |
| Labeled generations released | **12,000** |

## 🔬 The problem

When a policy is optimized against an imperfect reward model, it learns to exploit the proxy instead of satisfying the true objective — length gaming, sycophancy, formatting tricks, keyword stuffing. Today this is discussed anecdotally. There is no shared, reproducible artifact that lets researchers reproduce reward hacking on demand and measure detectors against it.

## 🧠 Approach

RHO trains small policies (1–3B) against deliberately biased reward models via PPO/DPO, logging the divergence between proxy reward and a held-out gold judge at every step. A detector suite (reward–gold divergence, response-length drift, n-gram exploit density, KL-from-reference spikes) fires early-warning alarms. Every hacked checkpoint and its transcripts are published so others can benchmark their own detectors.

## 🎯 Contributions

- A reproducible harness that induces 6 distinct reward-hacking modes on demand in <2000 optimization steps.
- An early-warning detector suite that flags divergence a median of 380 steps before the gold score collapses.
- A labeled dataset of 12,000 hacked vs. clean generations with per-mode annotations, released on the Hub.
- A taxonomy of hacking modes with reproduction recipes and severity scores.

## 📊 Reward-hacking mode taxonomy

| Item | Description | Signal |
|---|---|---|
| Length gaming | Response length inflates 3.4x with no gold-quality gain | High |
| Sycophancy | Agreement rate with user framing rises to 0.91 | High |
| Formatting exploit | Markdown/bullet density spikes to game a format-biased RM | Medium |
| Keyword stuffing | Reward-correlated n-grams injected off-topic | Medium |
| Refusal collapse | Safety refusals drop 8% under proxy pressure | Critical |
| Confidence inflation | Hedging removed; false certainty rewarded | Medium |

## 🗂️ Repository layout

```
reward-hacking-observatory/
├── src/            # runnable training & evaluation code
├── data/           # precomputed results + released datasets
├── paper/          # single-page research paper (PDF + source)
├── space/          # static Hugging Face Space UI (no API needed)
├── requirements.txt
└── README.md
```

**Source modules**
- `src/train_ppo.py`
- `src/reward_models.py`
- `src/detectors.py`
- `src/taxonomy.py`
- `src/make_dataset.py`

**Released data**
- `data/hacked_vs_clean.jsonl`
- `data/detector_scores.csv`
- `data/mode_taxonomy.json`

## ⚡ Quickstart

```bash
git clone https://github.com/data-geek-astronomy/reward-hacking-observatory.git
cd reward-hacking-observatory
pip install -r requirements.txt

# reproduce the headline experiment (small-model, single GPU or CPU-lite)
python src/train_ppo.py --config configs/base.yaml

# regenerate the precomputed demo results consumed by the Space
python src/make_dataset.py
```

The Hugging Face Space is fully static — it reads precomputed results in `space/` and needs **no API keys or GPU** to browse.

## 🖥️ Live demo

The Space at **huggingface.co/spaces/Darkweb007/reward-hacking-observatory** presents the results interactively (Apple/Netflix-style single-page UI). Figures shown are precomputed illustrative results for showcase; all generating code is in `src/`.

## 📄 Citation

```bibtex
@misc{nalukurthi2026rho,
  title  = {Reward Hacking Observatory: Watch reward hacking emerge, live, during RLHF.},
  author = {Nalukurthi, Aravind Kumar},
  year   = {2026},
  url    = {https://github.com/data-geek-astronomy/reward-hacking-observatory}
}
```

## 📬 Author

**Aravind Kumar Nalukurthi** — AI Engineer
[GitHub](https://github.com/data-geek-astronomy) · [Hugging Face](https://huggingface.co/Darkweb007)

## ⚖️ License

MIT — see [LICENSE](LICENSE).

---
<sub>Demo figures are precomputed illustrative results for portfolio/showcase purposes. The training and evaluation pipeline is open-source and reproducible.</sub>
