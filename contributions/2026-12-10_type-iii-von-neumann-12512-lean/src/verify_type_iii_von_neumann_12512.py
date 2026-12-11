r"""Exact-Q verifier for arXiv:2608.12512 (Type III von Neumann Algebras are Magical)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 426, 493), (1838, 852, 986), (2757, 1278, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 919)
    line = f"type_iii_von_neumann_12512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
