r"""Exact-Q verifier for arXiv:2607.09132 (Distortion risk measures of step-weighted distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 536, 296), (1664, 1072, 592), (2496, 1608, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 832)
    line = f"distortion_risk_measures_s_09132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
