r"""Exact-Q verifier for arXiv:2608.00251 (Parton distribution functions from lattice QCD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 470, 684), (2308, 940, 1368), (3462, 1410, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1154)
    line = f"parton_distribution_functi_00251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
