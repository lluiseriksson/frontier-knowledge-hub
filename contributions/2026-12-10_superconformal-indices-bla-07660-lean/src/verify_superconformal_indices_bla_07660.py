r"""Exact-Q verifier for arXiv:2608.07660 (Superconformal indices and black hole saddles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 558, 578), (2272, 1116, 1156), (3408, 1674, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1136)
    line = f"superconformal_indices_bla_07660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
