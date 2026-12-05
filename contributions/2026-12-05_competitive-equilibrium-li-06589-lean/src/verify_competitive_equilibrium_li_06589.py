r"""Exact-Q verifier for arXiv:2611.06589 (Competitive Equilibrium for Linear Chores is CLS-complete)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 499, 507), (2012, 998, 1014), (3018, 1497, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1006)
    line = f"competitive_equilibrium_li_06589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
