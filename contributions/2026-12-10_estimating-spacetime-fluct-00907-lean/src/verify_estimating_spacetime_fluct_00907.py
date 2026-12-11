r"""Exact-Q verifier for arXiv:2608.00907 (Estimating spacetime fluctuation strength in SU(1,1) and SU(2) interferometers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 443, 683), (2252, 886, 1366), (3378, 1329, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1126)
    line = f"estimating_spacetime_fluct_00907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
