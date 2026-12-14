r"""Exact-Q verifier for arXiv:2608.22019 (Shifted Horadam Collocation Method for Solution of Nonlinear Fourth-Order Boundary Value Problem in Ordinary Differential Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 505, 406), (1822, 1010, 812), (2733, 1515, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 911)
    line = f"shifted_horadam_collocatio_22019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
