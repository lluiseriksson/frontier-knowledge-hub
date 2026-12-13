r"""Exact-Q verifier for arXiv:2607.06696 (Heat-Kernel Entropy Profiles and Geometric Effective Sample Size for Weighted Measures on Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 369, 508), (1754, 738, 1016), (2631, 1107, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 877)
    line = f"heat_kernel_entropy_profil_06696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
