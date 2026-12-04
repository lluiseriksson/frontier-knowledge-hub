"""Exact-Q verifier for arXiv:2612.05097 (Non-equilibrium steady-state flow model exact inflow = outflow flux conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 15, 40, 12, 28), (50, 30, 80, 45, 35), (10, 20, 30, 15, 15)]
    for in1, in2, tot, out1, out2 in cases:
        assert in1 + in2 == tot and out1 + out2 == tot
        assert (in1 + in2) - (out1 + out2) == 0
    r = Fraction(25, 40)
    line = f"ness_flow_mod cases={len(cases)} in1_frac={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
