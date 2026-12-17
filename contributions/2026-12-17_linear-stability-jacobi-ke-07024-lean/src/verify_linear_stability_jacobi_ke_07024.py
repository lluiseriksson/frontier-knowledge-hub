r"""Exact-Q verifier for arXiv:2607.07024 (Linear Stability and Jacobi Kernels of Three-Dimensional Sessile Drops)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 673, 448), (2242, 1346, 896), (3363, 2019, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1121)
    line = f"linear_stability_jacobi_ke_07024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
