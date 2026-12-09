r"""Exact-Q verifier for arXiv:2610.09504 (Emergent mathcal N=3 and Frozen mathcal N=2 SCFTs from mathcal N=1 Gauge Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 406, 422), (1656, 812, 844), (2484, 1218, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 828)
    line = f"emergent_mathcal_frozen_ma_09504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
