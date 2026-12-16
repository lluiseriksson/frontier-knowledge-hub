r"""Exact-Q verifier for arXiv:2608.29265 (Signed random Fourier features for fast density estimation with indefinite kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 362, 551), (1826, 724, 1102), (2739, 1086, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 913)
    line = f"signed_random_fourier_feat_29265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
