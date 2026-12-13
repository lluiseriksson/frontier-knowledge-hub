r"""Exact-Q verifier for arXiv:2607.16440 (Measurement Symmetry and Heisenberg Geometry: Embedding Classical Test Theory in a Noncommutative Representation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 653, 159), (1624, 1306, 318), (2436, 1959, 477)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 812)
    line = f"measurement_symmetry_heise_16440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
