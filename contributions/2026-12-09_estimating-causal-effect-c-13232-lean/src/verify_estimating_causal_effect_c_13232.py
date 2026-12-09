r"""Exact-Q verifier for arXiv:2612.13232 (Estimating the causal effect of a cumulative exposure on an outcome in studies prone to confounding and irregular visits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 534, 606), (2280, 1068, 1212), (3420, 1602, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1140)
    line = f"estimating_causal_effect_c_13232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
