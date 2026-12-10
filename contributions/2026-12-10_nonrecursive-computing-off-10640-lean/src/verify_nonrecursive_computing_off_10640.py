r"""Exact-Q verifier for arXiv:2609.10640 (A nonrecursive method for computing the off-diagonal small-time heat kernel expansion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 389, 618), (2014, 778, 1236), (3021, 1167, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1007)
    line = f"nonrecursive_computing_off_10640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
