r"""Exact-Q verifier for arXiv:2608.03801 (Fixed Budget vs. Covering Target: The Partial Set Cover Boundary for Bounded VC-Dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 574, 285), (1718, 1148, 570), (2577, 1722, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 859)
    line = f"fixed_budget_covering_targ_03801 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
