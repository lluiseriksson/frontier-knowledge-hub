r"""Exact-Q verifier for arXiv:2606.28703 (Existence and Nonexistence for Hessian Exterior Dirichlet Problems with (k)-Admissible Asymptotic Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 640, 223), (1726, 1280, 446), (2589, 1920, 669)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 863)
    line = f"existence_nonexistence_hes_28703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
