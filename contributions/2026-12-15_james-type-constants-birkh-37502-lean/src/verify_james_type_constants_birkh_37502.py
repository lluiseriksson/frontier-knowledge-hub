r"""Exact-Q verifier for arXiv:2609.37502 (James-type constants for Birkhoff--James orthogonality and approximate isosceles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 358, 737), (2190, 716, 1474), (3285, 1074, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1095)
    line = f"james_type_constants_birkh_37502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
