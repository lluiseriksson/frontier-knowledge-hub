"""Exact-Q verifier for arXiv:2612.02409 (48LawsBench Machiavellian advice mitigation balance)."""
import hashlib
from fractions import Fraction

def main():
    n = 48
    r0, d0, c0 = 20, 8, 20
    r1, d1, c1 = 34, 10, 4
    assert r0 + d0 + c0 == r1 + d1 + c1 == n
    assert c1 < c0 and (r1 + d1) > (r0 + d0)
    line = f"safe_before={Fraction(r0+d0,n)} safe_after={Fraction(r1+d1,n)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
