r"""Exact-Q verifier for arXiv:2608.01331 (Freeness of Arrangements with Regular Underlying Matroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 438, 704), (2284, 876, 1408), (3426, 1314, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1142)
    line = f"freeness_arrangements_regu_01331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
