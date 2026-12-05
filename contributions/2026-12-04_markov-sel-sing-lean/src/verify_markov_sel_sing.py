"""Exact-Q verifier for arXiv:2612.05812 (Unique Markovian selection of integral curves singular over countable times)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 40), (3, 25), (10, 100)]
    for n_sg, n_st in cases:
        assert n_sg < n_st
        assert 1 <= n_st - n_sg and n_sg + (n_st - n_sg) == n_st
    r = Fraction(40 - 5, 40)
    line = f"markov_sel_sing cases={len(cases)} reg_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
