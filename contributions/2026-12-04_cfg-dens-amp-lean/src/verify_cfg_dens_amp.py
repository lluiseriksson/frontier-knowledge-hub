"""Exact-Q verifier for arXiv:2612.05170 (Classifier-Free Guidance exact affine extrapolation s_cfg = s_u + w*(s_c - s_u))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 14, 1, 14), (10, 14, 3, 22), (20, 25, 4, 40), (5, 5, 7, 5)]
    for su, sc, w, scfg in cases:
        assert su + w * (sc - su) == scfg
    r = Fraction(22, 14)
    line = f"cfg_dens_amp cases={len(cases)} amp_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
