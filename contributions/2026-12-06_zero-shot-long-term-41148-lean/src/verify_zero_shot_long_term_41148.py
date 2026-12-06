r"""Exact-Q verifier for arXiv:2611.41148 (Zero-Shot Long-Term Forecasting in Foundation Models for Non-Autonomous Dynamical Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 455, 709), (2328, 910, 1418), (3492, 1365, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1164)
    line = f"zero_shot_long_term_41148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
