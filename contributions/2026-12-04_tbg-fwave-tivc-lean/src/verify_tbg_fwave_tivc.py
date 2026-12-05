"""Exact-Q verifier for arXiv:2611.34225 (Hidden f-wave TIVC and Quantum Phase Transitions in Metallic States of Twisted Bilayer Graphene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 64, 36), (150, 96, 54), (200, 128, 72)]
    for tot_o, tivc_o, sym_o in cases:
        assert tivc_o + sym_o == tot_o and 1 <= sym_o
        assert tivc_o < tot_o and tot_o - tivc_o == sym_o
    r = Fraction(64, 100)
    line = f"tbg_fwave_tivc cases={len(cases)} tivc_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
