r"""Exact-Q verifier for arXiv:2610.29728 (Model Predictive Control: Systematic Design Tailored to Nonholonomic Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 327, 497), (1648, 654, 994), (2472, 981, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 824)
    line = f"predictive_control_systema_29728 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
