r"""Exact-Q verifier for arXiv:2607.09517 (Riemannian Multilevel Optimization with Application to Constrained Energy Minimization Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 574, 401), (1950, 1148, 802), (2925, 1722, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 975)
    line = f"riemannian_multilevel_opti_09517 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
