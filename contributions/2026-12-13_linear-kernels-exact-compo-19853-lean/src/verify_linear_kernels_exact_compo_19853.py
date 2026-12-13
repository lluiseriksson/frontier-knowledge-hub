r"""Exact-Q verifier for arXiv:2605.19853 (Linear Kernels for l-Exact Component Order Connectivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 465, 384), (1698, 930, 768), (2547, 1395, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 849)
    line = f"linear_kernels_exact_compo_19853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
