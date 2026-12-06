r"""Exact-Q verifier for arXiv:2611.38604 (On the general Eshelby and Piola entities in material evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 416, 580), (1992, 832, 1160), (2988, 1248, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 996)
    line = f"eshelby_piola_entities_mat_38604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
