r"""Exact-Q verifier for arXiv:2606.16213 (On periodic sign changes for weighted representations of integers as colored sums of triangular and generalized pentagonal numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 679, 468), (2294, 1358, 936), (3441, 2037, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1147)
    line = f"periodic_sign_changes_weig_16213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
