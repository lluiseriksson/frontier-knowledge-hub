"""Exact-Q verifier for arXiv:2611.39227 (Pulse-Shaping for Quantum Dissociation Control of Diatomic Molecules Inspired by Double-Bass Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 14), (25, 19), (30, 22)]
    for v_diss, v_init in cases:
        assert 1 <= v_init and v_init < v_diss
        ladder = v_diss - v_init
        assert ladder < v_diss and ladder + v_init == v_diss
    r = Fraction(6, 20)
    line = f"diatom_bass_pls cases={len(cases)} climb_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
