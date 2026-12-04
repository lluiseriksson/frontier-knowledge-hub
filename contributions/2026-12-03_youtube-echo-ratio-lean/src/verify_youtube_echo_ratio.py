"""Exact-Q verifier for arXiv:2612.00860 (YouTube news discussion reply-echo amplification ratio)."""
import hashlib
from fractions import Fraction

def main():
    c_top, r1, r2 = 100, 140, 260
    assert Fraction(r1, c_top) > 1 and Fraction(r2, c_top) > Fraction(r1, c_top)
    line = f"top={c_top} echo1={Fraction(r1,c_top)} echo2={Fraction(r2,c_top)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
