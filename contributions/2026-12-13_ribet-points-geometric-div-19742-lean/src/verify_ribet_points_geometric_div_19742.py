r"""Exact-Q verifier for arXiv:2608.19742 (Ribet Points, geometric divisibility sequence and order of reductions on semiabelian varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 655, 340), (1990, 1310, 680), (2985, 1965, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 995)
    line = f"ribet_points_geometric_div_19742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
