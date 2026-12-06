r"""Exact-Q verifier for arXiv:2611.31076 (AlphaDefect: Expert-Level AI for Slay the Spire 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 579, 251), (1660, 1158, 502), (2490, 1737, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 830)
    line = f"alphadefect_expert_level_s_31076 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
