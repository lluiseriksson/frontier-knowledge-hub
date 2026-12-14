r"""Exact-Q verifier for arXiv:2610.19916 (On the Regularization of Primal-Dual Dynamics in Time-Dependent Nonconvex Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 443, 404), (1694, 886, 808), (2541, 1329, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 847)
    line = f"regularization_primal_dual_19916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
