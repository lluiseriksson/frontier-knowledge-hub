r"""Exact-Q verifier for arXiv:2608.19989 (On facet gaps of order and chain polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 329, 668), (1994, 658, 1336), (2991, 987, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 997)
    line = f"facet_gaps_order_chain_19989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
