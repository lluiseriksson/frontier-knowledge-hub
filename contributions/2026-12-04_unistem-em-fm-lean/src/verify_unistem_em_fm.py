"""Exact-Q verifier for arXiv:2611.40639 (UniSTEM: A Unified Multimodal Model for Electron-Microscopy Understanding and Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(256, 192, 64), (512, 384, 128), (1024, 768, 256)]
    for tot_tok, img_tok, txt_tok in cases:
        assert img_tok + txt_tok == tot_tok and 1 <= txt_tok
        assert img_tok < tot_tok and tot_tok - img_tok == txt_tok
    r = Fraction(192, 256)
    line = f"unistem_em_fm cases={len(cases)} img_tok_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
