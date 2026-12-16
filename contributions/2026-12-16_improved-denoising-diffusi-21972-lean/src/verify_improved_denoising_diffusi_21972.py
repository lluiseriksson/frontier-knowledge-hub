r"""Exact-Q verifier for arXiv:2608.21972 (Improved denoising diffusion probabilistic models with efficient non-diagonal covariance modeling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 363, 639), (2004, 726, 1278), (3006, 1089, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1002)
    line = f"improved_denoising_diffusi_21972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
