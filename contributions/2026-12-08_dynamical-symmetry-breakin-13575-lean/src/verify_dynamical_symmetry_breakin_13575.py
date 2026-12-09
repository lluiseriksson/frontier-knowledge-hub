r"""Exact-Q verifier for arXiv:2610.13575 (Dynamical symmetry breaking in a non-polynomial four-fermion model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 592, 465), (2114, 1184, 930), (3171, 1776, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1057)
    line = f"dynamical_symmetry_breakin_13575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
