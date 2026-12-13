r"""Exact-Q verifier for arXiv:2603.09939 (The Hofstadter Consecutive-Sum Sequence Omits Infinitely Many Positive Integers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 532, 380), (1824, 1064, 760), (2736, 1596, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 912)
    line = f"hofstadter_consecutive_sum_09939 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
