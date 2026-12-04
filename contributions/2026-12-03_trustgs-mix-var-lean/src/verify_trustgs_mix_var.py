"""Exact-Q verifier for arXiv:2612.03164 (TrustGS ray alpha-compositing mixture variance identity)."""
import hashlib
from fractions import Fraction

def main():
    w1, w2 = Fraction(3, 10), Fraction(7, 10)
    c1, c2 = Fraction(4, 5), Fraction(1, 5)
    e_c = w1 * c1 + w2 * c2
    e_c2 = w1 * c1 * c1 + w2 * c2 * c2
    u_hat = e_c2 - e_c * e_c
    disagree = w1 * w2 * (c1 - c2) ** 2
    assert u_hat == disagree == Fraction(189, 2500)
    line = f"u_hat={u_hat} disagree={disagree}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
