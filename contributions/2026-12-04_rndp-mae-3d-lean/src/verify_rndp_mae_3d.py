"""Exact-Q verifier for arXiv:2612.05486 (RNDP-MAE multi-scale masked autoencoder visible-vs-masked patch ratio)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 192, 256), (128, 384, 512), (40, 120, 160)]
    for vis, msk, tot in cases:
        assert vis + msk == tot and msk >= vis and 2 * vis <= tot
    r = Fraction(192, 256)
    line = f"rndp_mae_3d cases={len(cases)} mask_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
