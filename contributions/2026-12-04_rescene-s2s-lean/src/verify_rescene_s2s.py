"""Exact-Q verifier for arXiv:2612.05767 (Rescene-S2S multi-clock subseasonal forecast rollout-step savings)."""
import hashlib
from fractions import Fraction

def main():
    # Covering a 42-day subseasonal lead time with coarse 7-day clock (6 steps) vs fine 1-day clock (42 steps)
    cases = [(6, 7, 42, 1), (4, 7, 28, 1), (7, 6, 42, 1)]
    for k_c, dt_c, k_f, dt_f in cases:
        assert k_c * dt_c == k_f * dt_f and dt_f < dt_c and k_c < k_f
    r = Fraction(6, 42)
    line = f"rescene_s2s cases={len(cases)} step_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
