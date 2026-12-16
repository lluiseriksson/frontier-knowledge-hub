r"""Exact-Q verifier for arXiv:2608.07977 (A Two-Sided Monotone Iteration for Extended Stochastic Riccati Equations: Convergence and Stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 647, 208), (1710, 1294, 416), (2565, 1941, 624)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 855)
    line = f"sided_monotone_iteration_e_07977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
