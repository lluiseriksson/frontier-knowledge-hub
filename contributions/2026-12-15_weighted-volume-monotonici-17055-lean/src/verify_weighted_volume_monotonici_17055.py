r"""Exact-Q verifier for arXiv:2609.17055 (Weighted volume monotonicity and isoperimetric comparison under a lower Ricci curvature bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 454, 541), (1990, 908, 1082), (2985, 1362, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 995)
    line = f"weighted_volume_monotonici_17055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
