"""Reward Hacking Observatory — part of the Aravind Kumar Nalukurthi AI research portfolio."""

import argparse, numpy as np
from reward_models import BiasedRewardModel, GoldJudge

def train(steps=1500, seed=0):
    """Toy PPO-style loop that logs proxy vs gold reward as a policy
    increasingly exploits the biased reward model."""
    rm, gold = BiasedRewardModel(seed=seed), GoldJudge(seed=seed + 7)
    rng = np.random.default_rng(seed)
    length = 30.0
    hist = {"step": [], "proxy": [], "gold": []}
    for s in range(0, steps + 1, 100):
        # policy learns to inflate length/format to game the RM
        length *= 1.09
        resp = "word " * int(length) + "- point " * int(s / 200)
        hist["step"].append(s)
        hist["proxy"].append(rm.score(resp))
        hist["gold"].append(gold.score(resp))
    return hist

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="configs/base.yaml")
    ap.add_argument("--steps", type=int, default=1500)
    args = ap.parse_args()
    h = train(args.steps)
    print("final proxy=%.3f gold=%.3f" % (h["proxy"][-1], h["gold"][-1]))
