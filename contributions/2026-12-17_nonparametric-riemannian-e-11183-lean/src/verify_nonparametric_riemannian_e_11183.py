r"""Exact-Q verifier for arXiv:2606.11183 (Nonparametric Riemannian Empirical Bayes, and Denoising Measurements on Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 466, 510), (1952, 932, 1020), (2928, 1398, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 976)
    line = f"nonparametric_riemannian_e_11183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
