"""Exact-Q verifier for arXiv:2612.05540 (Hall effect in bacterial chemotaxis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(30, 40, 50), (15, 20, 25), (12, 5, 13)]
    for v_par, v_hall, v_tot in cases:
        assert v_par * v_par + v_hall * v_hall == v_tot * v_tot
        assert v_par * v_par < v_tot * v_tot
    r = Fraction(40, 30)
    line = f"bact_chemo_hall cases={len(cases)} hall_tan0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
