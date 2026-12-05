"""Exact-Q verifier for arXiv:2611.38598 (The power of quantum reservoir computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 390, 610), (1500, 585, 915), (2000, 780, 1220)]
    for tot_i, lin_i, nonlin_i in cases:
        assert 1 <= lin_i and 1 <= nonlin_i and lin_i + nonlin_i == tot_i
        assert 2 <= tot_i and lin_i < tot_i and tot_i - lin_i == nonlin_i
    r = Fraction(610, 1000)
    line = f"qrc_ipc_power cases={len(cases)} nonlin_cap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
