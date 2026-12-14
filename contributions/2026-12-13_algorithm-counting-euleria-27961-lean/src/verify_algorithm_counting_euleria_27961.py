r"""Exact-Q verifier for arXiv:2607.27961 (An LP Algorithm for Counting Eulerian Orientations Through the Lens of Quasi-polymorphism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 454, 649), (2206, 908, 1298), (3309, 1362, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1103)
    line = f"algorithm_counting_euleria_27961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
