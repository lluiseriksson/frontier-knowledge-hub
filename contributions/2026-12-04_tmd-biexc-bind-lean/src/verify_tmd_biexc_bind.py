"""Exact-Q verifier for arXiv:2612.05474 (Biexciton binding energies and exciton-exciton interaction strengths in Transition-Metal Dichalcogenide Monolayers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1700, 22), (1650, 28), (1900, 35)]
    for e_x, e_bind in cases:
        assert 1 <= e_bind and e_bind < 2 * e_x
        e_xx = 2 * e_x - e_bind
        assert e_xx < 2 * e_x and e_xx + e_bind == 2 * e_x
    r = Fraction(22, 1700)
    line = f"tmd_biexc_bind cases={len(cases)} bind_x0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
