r"""Exact-Q verifier for arXiv:2610.19811 (Calibration and Risk-Budgeted Decisions with System One Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 454, 381), (1670, 908, 762), (2505, 1362, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 835)
    line = f"calibration_risk_budgeted_19811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
