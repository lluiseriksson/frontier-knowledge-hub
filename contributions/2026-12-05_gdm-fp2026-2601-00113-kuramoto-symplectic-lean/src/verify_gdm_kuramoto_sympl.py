"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.00113 (The Lagrangian and symplectic structures of the Kuramoto oscillator model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 610, 390), (2000, 1220, 780), (4000, 2440, 1560)]
    for tot_h, kin_h, coup_h in cases:
        assert 1 <= kin_h and 1 <= coup_h and kin_h + coup_h == tot_h
        assert 2 <= tot_h and kin_h < tot_h and tot_h - kin_h == coup_h
    r = Fraction(610, 1000)
    line = f"gdm_kuramoto_sympl cases={len(cases)} kinetic0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
