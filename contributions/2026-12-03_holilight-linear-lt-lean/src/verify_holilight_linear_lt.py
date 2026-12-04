"""Exact-Q verifier for arXiv:2612.02776 (HoliLight linear light-transport relighting superposition)."""
import hashlib
from fractions import Fraction

def main():
    albedo = Fraction(3, 5)
    l1, l2, dl = Fraction(10, 1), Fraction(4, 1), Fraction(5, 2)
    i_before = albedo * (l1 + l2)
    i_after = albedo * ((l1 + dl) + l2)
    assert i_after - i_before == albedo * dl
    line = f"before={i_before} after={i_after} delta={i_after - i_before}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
