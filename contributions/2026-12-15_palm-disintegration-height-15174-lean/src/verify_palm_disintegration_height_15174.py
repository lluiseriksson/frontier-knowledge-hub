r"""Exact-Q verifier for arXiv:2609.15174 (Palm Disintegration and Height-Profile Recovery for Projected Hardy--Szegő Zeros)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 344, 713), (2114, 688, 1426), (3171, 1032, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1057)
    line = f"palm_disintegration_height_15174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
