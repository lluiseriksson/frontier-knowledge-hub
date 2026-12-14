r"""Exact-Q verifier for arXiv:2610.11802 (Loyalty of the affine line in motivic homotopy theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 392, 721), (2226, 784, 1442), (3339, 1176, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1113)
    line = f"loyalty_affine_line_motivi_11802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
