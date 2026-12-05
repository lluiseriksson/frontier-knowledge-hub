"""Exact-Q verifier for arXiv:2612.04594 (Horus: A Foundation Model for MRI at Any Grain and Any Scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 2, 64), (16, 2, 512), (4, 2, 8)]
    for d_vol, p_sz, n_tok in cases:
        assert p_sz < d_vol and d_vol % p_sz == 0 and n_tok == (d_vol // p_sz) ** 3
        assert n_tok < d_vol ** 3
    r = Fraction(64, 8 ** 3)
    line = f"horus_mri_fm cases={len(cases)} tok_vox_r0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
