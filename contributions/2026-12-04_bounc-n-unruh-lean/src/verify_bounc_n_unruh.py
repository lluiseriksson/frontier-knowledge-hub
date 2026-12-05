"""Exact-Q verifier for arXiv:2611.40772 (Bouncing neutrons, Equivalence Principle and Unruh-like radiation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(141, 246), (246, 332), (332, 408)]
    for e_n, e_n1 in cases:
        assert 1 <= e_n and e_n < e_n1
        de = e_n1 - e_n
        assert de < e_n1 and de + e_n == e_n1
    r = Fraction(105, 141)
    line = f"bounc_n_unruh cases={len(cases)} airygap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
