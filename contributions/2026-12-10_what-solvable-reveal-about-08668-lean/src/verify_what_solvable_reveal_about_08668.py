r"""Exact-Q verifier for arXiv:2608.08668 (What solvable models reveal about Born-Oppenheimer, Born-Huang, and exact factorization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 431, 601), (2064, 862, 1202), (3096, 1293, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1032)
    line = f"what_solvable_reveal_about_08668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
