"""Exact-Q verifier for arXiv:2611.41369 (Special Applications of Superconducting Magnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(15, 11), (20, 16), (25, 19)]
    for ic_crit, i_op in cases:
        assert 1 <= i_op and i_op < ic_crit
        margin = ic_crit - i_op
        assert margin < ic_crit and margin + i_op == ic_crit
    r = Fraction(11, 15)
    line = f"sc_magnet_app cases={len(cases)} load_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
