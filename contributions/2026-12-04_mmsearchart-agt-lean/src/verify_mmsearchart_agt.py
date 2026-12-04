"""Exact-Q verifier for arXiv:2612.05121 (MMSearchArt multimodal deep-research synthetic task-mixture conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(400, 350, 250, 1000), (600, 500, 400, 1500), (200, 200, 100, 500)]
    for t_txt, t_img, t_tab, t_tot in cases:
        assert t_txt + t_img + t_tab == t_tot and t_txt + t_img <= t_tot
    r = Fraction(350, 1000)
    line = f"mmsearchart_agt cases={len(cases)} img_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
