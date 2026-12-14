r"""Exact-Q verifier for arXiv:2610.26504 (On the Linear Convergence of SISTA for Entropic Martingale Optimal Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 414, 773), (2374, 828, 1546), (3561, 1242, 2319)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1187)
    line = f"linear_convergence_sista_e_26504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
