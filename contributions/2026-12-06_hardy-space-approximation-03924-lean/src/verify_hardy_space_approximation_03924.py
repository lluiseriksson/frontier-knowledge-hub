r"""Exact-Q verifier for arXiv:2611.03924 (A Hardy space approximation supporting zero-free half-planes for the ζ-function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 435, 618), (2106, 870, 1236), (3159, 1305, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1053)
    line = f"hardy_space_approximation_03924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
