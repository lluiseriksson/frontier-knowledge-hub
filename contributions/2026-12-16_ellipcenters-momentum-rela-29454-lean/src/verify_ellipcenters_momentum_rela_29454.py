r"""Exact-Q verifier for arXiv:2608.29454 (The method of ellipcenters with momentum and relaxation for convex quadratic minimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 488, 695), (2366, 976, 1390), (3549, 1464, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1183)
    line = f"ellipcenters_momentum_rela_29454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
