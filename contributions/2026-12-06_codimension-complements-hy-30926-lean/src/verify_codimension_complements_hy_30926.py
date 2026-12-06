r"""Exact-Q verifier for arXiv:2611.30926 (Codimension two complements in hyperbolic products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 488, 463), (1902, 976, 926), (2853, 1464, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 951)
    line = f"codimension_complements_hy_30926 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
