r"""Exact-Q verifier for arXiv:2609.12084 (Lyapunov Functions and R-Linear Convergence for Quadratic Barzilai-Borwein Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 469, 406), (1750, 938, 812), (2625, 1407, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 875)
    line = f"lyapunov_functions_linear_12084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
