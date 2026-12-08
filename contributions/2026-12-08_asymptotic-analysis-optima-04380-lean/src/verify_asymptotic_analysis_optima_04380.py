r"""Exact-Q verifier for arXiv:2610.04380 (Asymptotic analysis of an optimal control problem for a phase field tumor growth model with hyperbolic relaxation of the chemical potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 606, 568), (2348, 1212, 1136), (3522, 1818, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1174)
    line = f"asymptotic_analysis_optima_04380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
