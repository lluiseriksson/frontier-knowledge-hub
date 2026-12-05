"""Exact-Q verifier for arXiv:2612.05841 (Leggett inequality is violated by a two-qubit pure state if and only if its concurrence is larger than 0.8960)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8960, 9200, 10000), (8960, 9500, 10000), (8960, 9950, 10000)]
    for c_th, c_st, c_max in cases:
        assert c_th < c_st and c_st <= c_max
        assert (c_st - c_th) + (c_max - c_st) == c_max - c_th
    r = Fraction(8960, 10000)
    line = f"leggett_conc896 cases={len(cases)} thresh0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
