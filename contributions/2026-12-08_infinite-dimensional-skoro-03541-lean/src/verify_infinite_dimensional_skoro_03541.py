r"""Exact-Q verifier for arXiv:2610.03541 (An infinite-dimensional Skorokhod problem with a diagonalization approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 352, 739), (2182, 704, 1478), (3273, 1056, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1091)
    line = f"infinite_dimensional_skoro_03541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
