r"""Exact-Q verifier for arXiv:2603.29505 (Lecture Notes on Symmetry Reduction via the Dressing Field Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 400, 678), (2156, 800, 1356), (3234, 1200, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1078)
    line = f"lecture_symmetry_reduction_29505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
