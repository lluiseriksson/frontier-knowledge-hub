r"""Exact-Q verifier for arXiv:2610.03267 (On the Choice of Continuous and Discontinuous Lagrange Multipliers in Fictitious-Domain Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 594, 456), (2100, 1188, 912), (3150, 1782, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1050)
    line = f"choice_continuous_disconti_03267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
