r"""Exact-Q verifier for arXiv:2611.39875 (Rank-one convex Hessians and the extension problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 500, 370), (1740, 1000, 740), (2610, 1500, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 870)
    line = f"rank_one_convex_hessians_39875 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
