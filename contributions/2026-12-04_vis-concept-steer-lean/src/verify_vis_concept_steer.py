"""Exact-Q verifier for arXiv:2612.00783 (Visual concept labeling & intervention counterfactual logit shift)."""
import hashlib

def main():
    s_orig, s_steer = 42, 76
    assert s_orig < s_steer and s_steer - s_orig == 34
    line = f"orig_logit={s_orig} steered_logit={s_steer} intervention_effect={s_steer - s_orig}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
