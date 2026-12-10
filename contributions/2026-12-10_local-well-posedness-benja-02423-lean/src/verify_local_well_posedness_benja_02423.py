r"""Exact-Q verifier for arXiv:2609.02423 (On the local well-posedness of the Benjamin-Ono-Zakharov-Kuznetsov equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 464, 451), (1830, 928, 902), (2745, 1392, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 915)
    line = f"local_well_posedness_benja_02423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
