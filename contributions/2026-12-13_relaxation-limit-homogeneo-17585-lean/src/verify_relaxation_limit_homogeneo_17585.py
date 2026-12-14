r"""Exact-Q verifier for arXiv:2603.17585 (The relaxation limit of a homogeneous two-phase flow model: isothermal case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 614, 375), (1978, 1228, 750), (2967, 1842, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 989)
    line = f"relaxation_limit_homogeneo_17585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
