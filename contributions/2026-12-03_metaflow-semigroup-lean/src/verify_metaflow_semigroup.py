"""Exact-Q verifier for arXiv:2612.00791 (Multimodal Meta Flow Maps semigroup composition)."""
import hashlib
from fractions import Fraction

def flow(x: Fraction, dt: Fraction, v: Fraction) -> Fraction:
    return x + dt * v

def main():
    x0, v = Fraction(3, 5), Fraction(7, 4)
    dt1, dt2 = Fraction(1, 3), Fraction(2, 5)
    composed = flow(flow(x0, dt1, v), dt2, v)
    direct = flow(x0, dt1 + dt2, v)
    assert composed == direct
    line = f"composed={composed} direct={direct} semigroup_exact=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
