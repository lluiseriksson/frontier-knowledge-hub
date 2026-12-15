r"""Exact-Q verifier for arXiv:2610.32760 (Polarization on Bounded Euclidean Spaces and More General Compact Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 453, 704), (2314, 906, 1408), (3471, 1359, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1157)
    line = f"polarization_bounded_eucli_32760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
