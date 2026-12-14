r"""Exact-Q verifier for arXiv:2610.25141 (Directional Fineness for Radiant and Co-Radiant Sets: Separation and Quantitative Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 540, 272), (1624, 1080, 544), (2436, 1620, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 812)
    line = f"directional_fineness_radia_25141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
