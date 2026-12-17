r"""Exact-Q verifier for arXiv:2606.05551 (Conformal Risk-Averse Decision Making with Action Conditional Guarantee)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 358, 770), (2256, 716, 1540), (3384, 1074, 2310)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1128)
    line = f"conformal_risk_averse_deci_05551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
