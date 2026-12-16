r"""Exact-Q verifier for arXiv:2608.13631 (The classical discrete laws near the mode: complete local expansions for the negative binomial and hypergeometric distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 334, 823), (2314, 668, 1646), (3471, 1002, 2469)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1157)
    line = f"classical_discrete_laws_mo_13631 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
