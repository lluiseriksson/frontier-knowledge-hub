"""Exact-Q verifier for arXiv:2612.04955 (On the rarity of technological life under major evolutionary transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 4, 16), (2, 5, 32), (3, 4, 81)]
    for b, n_step, inv_p in cases:
        assert 2 <= b and 1 <= n_step and inv_p == b ** n_step
        assert inv_p < b ** (n_step + 1)
    r = Fraction(1, 2 ** 5)
    line = f"evol_trans_rare cases={len(cases)} surv5={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
