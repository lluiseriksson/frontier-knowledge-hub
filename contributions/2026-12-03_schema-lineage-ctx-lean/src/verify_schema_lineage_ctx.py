"""Exact-Q verifier for arXiv:2612.00941 (Distilled schema lineage context compression)."""
import hashlib
from fractions import Fraction

def main():
    l_code, l_lin = 4096, 256
    saved = l_code - l_lin
    quad_saved = l_code**2 - l_lin**2
    assert quad_saved == (l_code - l_lin) * (l_code + l_lin)
    assert Fraction(l_code**2, l_lin**2) == Fraction(256, 1)
    line = f"code={l_code} lin={l_lin} tok_saved={saved} attn_speedup=256x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
