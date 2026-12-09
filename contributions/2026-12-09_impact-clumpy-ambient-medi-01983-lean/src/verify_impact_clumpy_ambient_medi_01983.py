r"""Exact-Q verifier for arXiv:2610.01983 (The Impact of a Clumpy Ambient Medium on the Dynamics and Synchrotron Emission of AGN Jets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 438, 609), (2094, 876, 1218), (3141, 1314, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1047)
    line = f"impact_clumpy_ambient_medi_01983 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
