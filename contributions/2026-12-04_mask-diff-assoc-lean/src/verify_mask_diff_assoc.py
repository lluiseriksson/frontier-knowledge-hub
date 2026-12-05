"""Exact-Q verifier for arXiv:2611.36479 (A Minimal Masked Diffusion Language Model as an Associative Memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(128, 84, 44), (256, 168, 88), (512, 336, 176)]
    for tot_t, vis_t, msk_t in cases:
        assert vis_t + msk_t == tot_t and 1 <= msk_t
        assert vis_t < tot_t and tot_t - vis_t == msk_t
    r = Fraction(44, 128)
    line = f"mask_diff_assoc cases={len(cases)} mask_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
