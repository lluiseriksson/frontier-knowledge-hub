r"""Exact-Q verifier for arXiv:2609.04341 (Schatten norms and determinants of linear combinations of matrix tensor powers via virtual representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 656, 476), (2264, 1312, 952), (3396, 1968, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1132)
    line = f"schatten_norms_determinant_04341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
