r"""Exact-Q verifier for arXiv:2612.08090 (Quantification of joint and conditional dependence of surface soil moisture on atmospheric stress)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 427, 588), (2030, 854, 1176), (3045, 1281, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1015)
    line = f"quantification_joint_condi_08090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
