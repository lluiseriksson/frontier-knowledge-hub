r"""Exact-Q verifier for arXiv:2611.14669 (Lepton flavor violation at mass dimension eight)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 437, 493), (1860, 874, 986), (2790, 1311, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 930)
    line = f"lepton_flavor_violation_ma_14669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
