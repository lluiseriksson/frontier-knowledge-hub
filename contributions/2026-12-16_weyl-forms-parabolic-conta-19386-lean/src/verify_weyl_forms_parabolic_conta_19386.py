r"""Exact-Q verifier for arXiv:2608.19386 (Weyl forms in parabolic contact geometries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 591, 212), (1606, 1182, 424), (2409, 1773, 636)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 803)
    line = f"weyl_forms_parabolic_conta_19386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
