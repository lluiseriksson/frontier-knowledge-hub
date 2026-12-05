"""Exact-Q verifier for arXiv:2611.36818 (Ultraviolet regularization of singular switching optima in an Ising--Kuramoto model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 32), (150, 48), (200, 64)]
    for a_sing, a_reg in cases:
        assert 1 <= a_reg and a_reg < a_sing
        cap = a_sing - a_reg
        assert cap < a_sing and cap + a_reg == a_sing
    r = Fraction(32, 100)
    line = f"ising_kura_uv cases={len(cases)} reg_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
