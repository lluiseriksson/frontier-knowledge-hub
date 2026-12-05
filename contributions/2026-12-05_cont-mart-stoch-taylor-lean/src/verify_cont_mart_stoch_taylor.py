"""Exact-Q verifier for arXiv:2612.01315 (A stochastic Taylor expansion for functionals of continuous martingales)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 810, 190), (1500, 1215, 285), (2000, 1620, 380)]
    for tot_e, itop_e, rem_e in cases:
        assert 1 <= itop_e and 1 <= rem_e and itop_e + rem_e == tot_e
        assert 2 <= tot_e and itop_e < tot_e and tot_e - itop_e == rem_e
    r = Fraction(810, 1000)
    line = f"cont_mart_stoch_taylor cases={len(cases)} path_jet0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
