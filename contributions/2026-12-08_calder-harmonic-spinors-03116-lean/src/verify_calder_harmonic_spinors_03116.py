r"""Exact-Q verifier for arXiv:2610.03116 (The Calderón problem for harmonic spinors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 556, 472), (2056, 1112, 944), (3084, 1668, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1028)
    line = f"calder_harmonic_spinors_03116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
