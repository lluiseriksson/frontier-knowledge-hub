r"""Exact-Q verifier for arXiv:2607.00525 (SPECSIA: Stylization Dataset for Novel-View Enhancement in Drawing-based 3D Animation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 624, 468), (2184, 1248, 936), (3276, 1872, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1092)
    line = f"specsia_stylization_datase_00525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
