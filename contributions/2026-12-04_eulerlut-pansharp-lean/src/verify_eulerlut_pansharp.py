"""Exact-Q verifier for arXiv:2612.01221 (Euler-LUT complex-number product modulus-squared identity)."""
import hashlib

def main():
    a, b, c, d = 3, 4, 5, 12
    re = a * c - b * d
    im = a * d + b * c
    lhs = re * re + im * im
    rhs = (a * a + b * b) * (c * c + d * d)
    assert lhs == rhs == 4225
    line = f"norm2_prod={lhs} prod_norm2={rhs}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
