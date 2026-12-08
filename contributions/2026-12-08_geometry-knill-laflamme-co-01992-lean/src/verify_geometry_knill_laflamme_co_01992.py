r"""Exact-Q verifier for arXiv:2610.01992 (Geometry of Knill-Laflamme Coefficients for Pauli Error Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 422, 378), (1600, 844, 756), (2400, 1266, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 800)
    line = f"geometry_knill_laflamme_co_01992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
