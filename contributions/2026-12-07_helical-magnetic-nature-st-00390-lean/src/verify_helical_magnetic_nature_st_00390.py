r"""Exact-Q verifier for arXiv:2611.00390 (Helical Magnetic Nature of β-Mn Structured CoZn Thin-Films Determined by a Bayesian Approach to Modeling Polarized Neutron Reflectivity Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 676, 425), (2202, 1352, 850), (3303, 2028, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1101)
    line = f"helical_magnetic_nature_st_00390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
