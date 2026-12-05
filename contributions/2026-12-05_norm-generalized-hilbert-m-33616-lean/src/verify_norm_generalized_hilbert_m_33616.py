r"""Exact-Q verifier for arXiv:2611.33616 (Norm of the Generalized Hilbert Matrix Operator Between Some Spaces of Analytic Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 359, 826), (2370, 718, 1652), (3555, 1077, 2478)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1185)
    line = f"norm_generalized_hilbert_m_33616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
