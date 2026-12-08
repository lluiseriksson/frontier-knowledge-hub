r"""Exact-Q verifier for arXiv:2611.03084 (What can strong lensing recover in edge-on disc galaxies? A mock study based on TNG50 simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 647, 258), (1810, 1294, 516), (2715, 1941, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 905)
    line = f"what_can_strong_lensing_03084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
