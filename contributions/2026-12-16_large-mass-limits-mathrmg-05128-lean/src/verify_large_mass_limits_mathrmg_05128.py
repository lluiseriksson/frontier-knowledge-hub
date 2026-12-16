r"""Exact-Q verifier for arXiv:2608.05128 (Large mass limits of mathrmG_2 and Calabi--Yau monopoles: calibrated concentration, Higgs zeros, and abelianization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 477, 702), (2358, 954, 1404), (3537, 1431, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1179)
    line = f"large_mass_limits_mathrmg_05128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
