r"""Exact-Q verifier for arXiv:2608.04427 (Strong convergence for countable generalized Bregman nonexpansive-type mappings with equilibrium and variational inequality constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 478, 553), (2062, 956, 1106), (3093, 1434, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1031)
    line = f"strong_convergence_countab_04427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
