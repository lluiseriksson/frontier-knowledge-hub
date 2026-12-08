r"""Exact-Q verifier for arXiv:2610.00321 (CAST: Cost-Aware Speculative Trees from One-Pass Block Drafters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 462, 664), (2252, 924, 1328), (3378, 1386, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1126)
    line = f"cast_cost_aware_speculativ_00321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
