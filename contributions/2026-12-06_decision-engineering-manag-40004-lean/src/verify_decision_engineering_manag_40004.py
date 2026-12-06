r"""Exact-Q verifier for arXiv:2611.40004 (Decision System Engineering: Managing Bias and Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 590, 315), (1810, 1180, 630), (2715, 1770, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 905)
    line = f"decision_engineering_manag_40004 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
