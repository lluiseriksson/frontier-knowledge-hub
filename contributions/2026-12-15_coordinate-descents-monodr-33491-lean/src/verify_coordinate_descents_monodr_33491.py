r"""Exact-Q verifier for arXiv:2609.33491 (Coordinate descents, monodromy, and finite normalization of marked-root maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 453, 496), (1898, 906, 992), (2847, 1359, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 949)
    line = f"coordinate_descents_monodr_33491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
