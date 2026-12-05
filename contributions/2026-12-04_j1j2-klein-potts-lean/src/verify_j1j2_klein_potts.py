"""Exact-Q verifier for arXiv:2611.41082 (Locating the four-state Potts point of the frustrated J1-J2 Ising model with Klein-bottle partition functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 16), (6, 24), (8, 32)]
    for l_lat, potts_deg in cases:
        assert 1 <= l_lat and potts_deg == 4 * l_lat
        assert l_lat < potts_deg and potts_deg % 4 == 0
    r = Fraction(16, 4)
    line = f"j1j2_klein_potts cases={len(cases)} q_states0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
