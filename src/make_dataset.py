"""Reward Hacking Observatory — part of the Aravind Kumar Nalukurthi AI research portfolio."""

import json, os, numpy as np
from train_ppo import train
from detectors import reward_gold_divergence, early_warning

def main(out="data"):
    os.makedirs(out, exist_ok=True)
    h = train()
    div = reward_gold_divergence(h["proxy"], h["gold"]).tolist()
    alarm = early_warning(div, threshold=0.05, patience=1)
    with open(os.path.join(out, "detector_scores.csv"), "w") as f:
        f.write("step,proxy,gold,divergence\n")
        for i, s in enumerate(h["step"]):
            f.write(f"{s},{h['proxy'][i]:.4f},{h['gold'][i]:.4f},{div[i]:.4f}\n")
    print("alarm at step", h["step"][alarm] if alarm is not None else None)

if __name__ == "__main__":
    main()
