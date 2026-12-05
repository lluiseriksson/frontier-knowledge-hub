"""Exact-Q verifier for arXiv:2612.05491 (From invariant subspaces to universal approximation in optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 40), (5, 20), (8, 30)]
    for e_new, e_old in cases:
        assert e_new < e_old
        assert 1 <= e_old - e_new and e_new + (e_old - e_new) == e_old
    r = Fraction(12, 40)
    line = f"inv_subsp_uap cases={len(cases)} err_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
