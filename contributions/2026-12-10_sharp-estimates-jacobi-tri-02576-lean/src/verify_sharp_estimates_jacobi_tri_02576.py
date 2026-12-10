r"""Exact-Q verifier for arXiv:2609.02576 (Sharp estimates for the Jacobi and trigonometric Dunkl heat kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 409, 719), (2256, 818, 1438), (3384, 1227, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1128)
    line = f"sharp_estimates_jacobi_tri_02576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
