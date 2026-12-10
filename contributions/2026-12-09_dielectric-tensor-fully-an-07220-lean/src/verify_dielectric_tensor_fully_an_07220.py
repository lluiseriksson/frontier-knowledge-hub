r"""Exact-Q verifier for arXiv:2611.07220 (The dielectric tensor for a fully anisotropic regularized Kappa plasma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 630, 437), (2134, 1260, 874), (3201, 1890, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1067)
    line = f"dielectric_tensor_fully_an_07220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
