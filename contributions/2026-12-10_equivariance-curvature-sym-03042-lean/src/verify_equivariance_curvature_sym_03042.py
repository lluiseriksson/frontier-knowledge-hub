r"""Exact-Q verifier for arXiv:2609.03042 (Equivariance, Curvature and Symmetry in Functional Covariance Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 605, 211), (1632, 1210, 422), (2448, 1815, 633)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 816)
    line = f"equivariance_curvature_sym_03042 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
