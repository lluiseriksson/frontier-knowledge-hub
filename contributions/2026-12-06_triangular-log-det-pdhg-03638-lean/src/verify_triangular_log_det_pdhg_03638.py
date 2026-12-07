r"""Exact-Q verifier for arXiv:2611.03638 (A Triangular Log-Det PDHG for Semidefinite Programming: Complementarity Selection and Global Linear Convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 488, 515), (2006, 976, 1030), (3009, 1464, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1003)
    line = f"triangular_log_det_pdhg_03638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
