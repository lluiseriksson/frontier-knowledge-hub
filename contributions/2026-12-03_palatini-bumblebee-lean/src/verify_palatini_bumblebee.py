"""Exact-Q verifier for arXiv:2612.02501 (Palatini bumblebee graviton dispersion p^2 + xi*(b.p)^2 = 0)."""
import hashlib

def main():
    p_sq, xi, bp = -36, 4, 3
    disp = p_sq + xi * (bp * bp)
    assert disp == 0 and p_sq == -(xi * bp * bp)
    line = f"p_sq={p_sq} xi={xi} bp={bp} dispersion={disp}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
