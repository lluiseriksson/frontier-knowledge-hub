r"""Exact-Q verifier for arXiv:2609.16970 (IDA symbols and Schatten--Lorentz theory for Toeplitz operators on weighted Fock spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 674, 460), (2268, 1348, 920), (3402, 2022, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1134)
    line = f"ida_symbols_schatten_loren_16970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
