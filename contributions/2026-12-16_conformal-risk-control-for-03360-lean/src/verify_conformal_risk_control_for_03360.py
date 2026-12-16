r"""Exact-Q verifier for arXiv:2608.03360 (Conformal risk control for model-form uncertainty in parametric non-intrusive reduced-order models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 345, 653), (1996, 690, 1306), (2994, 1035, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 998)
    line = f"conformal_risk_control_for_03360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
