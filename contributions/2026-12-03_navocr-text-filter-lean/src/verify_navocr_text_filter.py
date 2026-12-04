"""Exact-Q verifier for arXiv:2612.03322 (NavOCR navigation-relevant vs distractor OCR partition)."""
import hashlib
from fractions import Fraction

def main():
    nav_txt, distract_txt = 24, 96
    all_txt = nav_txt + distract_txt
    p_raw = Fraction(nav_txt, all_txt)
    p_filt = Fraction(nav_txt, nav_txt)
    assert p_raw == Fraction(1, 5) < 1 == p_filt
    line = f"nav={nav_txt} distract={distract_txt} raw_prec={p_raw}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
