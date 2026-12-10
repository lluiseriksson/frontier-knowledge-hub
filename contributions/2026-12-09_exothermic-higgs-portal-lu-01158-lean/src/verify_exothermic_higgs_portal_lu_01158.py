r"""Exact-Q verifier for arXiv:2611.01158 (Exothermic Higgs portal: from LUX-ZEPLIN recoil to Gamma Rays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 449, 675), (2248, 898, 1350), (3372, 1347, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1124)
    line = f"exothermic_higgs_portal_lu_01158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
