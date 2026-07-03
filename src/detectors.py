"""Reward Hacking Observatory — part of the Aravind Kumar Nalukurthi AI research portfolio."""

import numpy as np

def reward_gold_divergence(proxy, gold):
    """Rolling gap between proxy reward and gold reward."""
    proxy, gold = np.asarray(proxy), np.asarray(gold)
    return proxy - gold

def length_drift(lengths, baseline):
    return np.asarray(lengths) / max(baseline, 1e-6)

def early_warning(divergence, threshold=0.15, patience=2):
    """Return the first step index where divergence stays above threshold."""
    run = 0
    for i, d in enumerate(divergence):
        run = run + 1 if d > threshold else 0
        if run >= patience:
            return i - patience + 1
    return None
