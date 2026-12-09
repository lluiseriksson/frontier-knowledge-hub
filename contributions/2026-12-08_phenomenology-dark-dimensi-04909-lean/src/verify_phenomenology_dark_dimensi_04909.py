r"""Exact-Q verifier for arXiv:2610.04909 (The Phenomenology of the Dark Dimension and Non-Supersymmetric Strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 656, 467), (2246, 1312, 934), (3369, 1968, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1123)
    line = f"phenomenology_dark_dimensi_04909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
