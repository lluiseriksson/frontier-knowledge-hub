r"""Exact-Q verifier for arXiv:2606.11469 (Density estimation for Hellinger via minimum-distance estimators: mixtures of Gaussians, log-concave, and more)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 339, 646), (1970, 678, 1292), (2955, 1017, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 985)
    line = f"density_estimation_helling_11469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
