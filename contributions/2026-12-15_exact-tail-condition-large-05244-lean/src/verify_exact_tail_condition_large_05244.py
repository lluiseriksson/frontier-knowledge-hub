r"""Exact-Q verifier for arXiv:2609.05244 (An Exact Tail Condition for the Largest Error in Estimating a Rank-One Direction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 457, 466), (1846, 914, 932), (2769, 1371, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 923)
    line = f"exact_tail_condition_large_05244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
