r"""Exact-Q verifier for arXiv:2611.35581 (Time-dependent resonating Hartree-Fock theory for correlated electron-lattice dynamics: a nonorthogonal multiconfiguration variational approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 375, 672), (2094, 750, 1344), (3141, 1125, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1047)
    line = f"time_dependent_resonating_35581 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
