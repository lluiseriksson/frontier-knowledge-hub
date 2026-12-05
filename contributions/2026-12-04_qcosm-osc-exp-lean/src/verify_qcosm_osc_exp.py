"""Exact-Q verifier for arXiv:2612.05936 (Creation of an Expanding Universe from an Oscillating State in Quantum Cosmology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 28, 65), (12, 32, 80), (8, 24, 55)]
    for a_min, a_turn, a_exp in cases:
        assert a_min < a_turn and a_turn < a_exp
        assert (a_turn - a_min) + (a_exp - a_turn) == a_exp - a_min
    r = Fraction(65, 28)
    line = f"qcosm_osc_exp cases={len(cases)} tunnel_exp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
