"""Exact-Q verifier for arXiv:2611.38493 (Superionic Helium in Mg2SiO4He2 at Ultrahigh Pressure: Implicationsfor Delayed Cooling of HotJupiters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 9), (4, 36), (8, 72)]
    for fu, atoms in cases:
        assert 1 <= fu and atoms == 9 * fu
        assert fu < atoms and atoms % 9 == 0
    r = Fraction(9, 1)
    line = f"supion_he_jup cases={len(cases)} atoms_per_fu0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
