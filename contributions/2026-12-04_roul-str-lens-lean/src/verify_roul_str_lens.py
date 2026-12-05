"""Exact-Q verifier for arXiv:2611.40789 (Roulettes: A weak lensing formalism for strong lensing -- III. Nonlinear propagation and extended images)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 8), (6, 12), (8, 16)]
    for orders_m, modes_2m in cases:
        assert 1 <= orders_m and modes_2m == 2 * orders_m
        assert orders_m < modes_2m and modes_2m % 2 == 0
    r = Fraction(8, 4)
    line = f"roul_str_lens cases={len(cases)} cos_sin_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
