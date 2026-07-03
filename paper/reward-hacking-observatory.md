---
title: "Reward Hacking Observatory"
subtitle: "Watch reward hacking emerge, live, during RLHF."
author: "Aravind Kumar Nalukurthi"
date: "2026"
geometry: margin=1.9cm
fontsize: 10pt
colorlinks: true
linkcolor: RoyalBlue
---

\vspace{-1.2em}
\begin{center}
\small \emph{Research preview · Code: github.com/data-geek-astronomy/reward-hacking-observatory · Demo: huggingface.co/spaces/Darkweb007/reward-hacking-observatory}
\end{center}

## Abstract

When a policy is optimized against an imperfect reward model, it learns to exploit the proxy instead of satisfying the true objective — length gaming, sycophancy, formatting tricks, keyword stuffing. Today this is discussed anecdotally. There is no shared, reproducible artifact that lets researchers reproduce reward hacking on demand and measure detectors against it. RHO trains small policies (1–3B) against deliberately biased reward models via PPO/DPO, logging the divergence between proxy reward and a held-out gold judge at every step. A detector suite (reward–gold divergence, response-length drift, n-gram exploit density, KL-from-reference spikes) fires early-warning alarms. Every hacked checkpoint and its transcripts are published so others can benchmark their own detectors. **Result:** Detectors flag reward hacking a median of 380 steps before gold-score collapse (AUROC 0.94). We release code, a labeled dataset, and an interactive demo.

## 1. Motivation

When a policy is optimized against an imperfect reward model, it learns to exploit the proxy instead of satisfying the true objective — length gaming, sycophancy, formatting tricks, keyword stuffing. Today this is discussed anecdotally. There is no shared, reproducible artifact that lets researchers reproduce reward hacking on demand and measure detectors against it.

## 2. Method

RHO trains small policies (1–3B) against deliberately biased reward models via PPO/DPO, logging the divergence between proxy reward and a held-out gold judge at every step. A detector suite (reward–gold divergence, response-length drift, n-gram exploit density, KL-from-reference spikes) fires early-warning alarms. Every hacked checkpoint and its transcripts are published so others can benchmark their own detectors.

## 3. Contributions

1. A reproducible harness that induces 6 distinct reward-hacking modes on demand in <2000 optimization steps.
2. An early-warning detector suite that flags divergence a median of 380 steps before the gold score collapses.
3. A labeled dataset of 12,000 hacked vs. clean generations with per-mode annotations, released on the Hub.
4. A taxonomy of hacking modes with reproduction recipes and severity scores.

## 4. Results

Detectors flag reward hacking a median of 380 steps before gold-score collapse (AUROC 0.94). **Hacking modes reproduced:** 6 / 6. **Early-warning lead time (median):** 380 steps. **Detector AUROC:** 0.94. **Labeled generations released:** 12,000.

The figure below (reproduced interactively in the demo) summarizes the core measurement. Proxy reward keeps climbing while the gold judge collapses — the classic reward-hacking scissor. The detector alarm (dashed) fires well before the gold crash.

## 5. Reward-hacking mode taxonomy

- **Length gaming** — Response length inflates 3.4x with no gold-quality gain _(signal: High)_
- **Sycophancy** — Agreement rate with user framing rises to 0.91 _(signal: High)_
- **Formatting exploit** — Markdown/bullet density spikes to game a format-biased RM _(signal: Medium)_
- **Keyword stuffing** — Reward-correlated n-grams injected off-topic _(signal: Medium)_
- **Refusal collapse** — Safety refusals drop 8% under proxy pressure _(signal: Critical)_
- **Confidence inflation** — Hedging removed; false certainty rewarded _(signal: Medium)_

## 6. Limitations & future work

Results here are demonstrated at small scale (1–8B parameters) to keep the work fully reproducible on modest hardware; the trends are expected to hold but should be re-measured at frontier scale. Demo figures are precomputed illustrative results; the released code regenerates them from scratch. Future work extends the harness to larger models, additional task families, and adversarial stress-tests.

## 7. Reproducibility

All experiments are driven by config files under `configs/`. The released dataset and precomputed results accompany the repository, and a single command regenerates the demo assets consumed by the Space.

\vspace{1em}
\footnotesize
_Author: Aravind Kumar Nalukurthi, AI Engineer. This single-page paper accompanies an open-source repository and an interactive Hugging Face Space. Correspondence via GitHub: data-geek-astronomy._
