"""Exact-Q verifier for arXiv:2612.00613 (Multi-emulator atmospheric ensemble quadratic error convexity)."""
import hashlib
from fractions import Fraction

def main():
    e1, e2 = Fraction(3, 2), Fraction(-1, 2)
    ens_err = (e1 + e2) / 2
    assert ens_err ** 2 <= (e1 ** 2 + e2 ** 2) / 2
    assert (e1 ** 2 + e2 ** 2) / 2 - ens_err ** 2 == ((e1 - e2) / 2) ** 2
    line = f"e1={e1} e2={e2} ens_sq={ens_err**2} avg_sq={(e1**2+e2**2)/2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
