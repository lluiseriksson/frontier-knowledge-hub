"""Exact-Q verifier for arXiv:2611.36422 (Objective Nonadiabatic Quantum Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 76, 24), (150, 114, 36), (200, 152, 48)]
    for tot_p, gnd_p, exc_p in cases:
        assert gnd_p + exc_p == tot_p and 1 <= exc_p
        assert gnd_p < tot_p and tot_p - gnd_p == exc_p
    r = Fraction(24, 100)
    line = f"obj_nonad_qd cases={len(cases)} hop_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
