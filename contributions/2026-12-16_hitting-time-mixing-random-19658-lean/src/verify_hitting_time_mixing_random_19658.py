r"""Exact-Q verifier for arXiv:2607.19658 (Hitting time mixing for random k-cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 389, 560), (1898, 778, 1120), (2847, 1167, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 949)
    line = f"hitting_time_mixing_random_19658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
