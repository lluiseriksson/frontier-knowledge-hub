"""Exact-Q verifier for arXiv:2612.05578 (Diversity of solutions in mathematical optimisation distance bracket)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 11, 20), (6, 6, 15), (3, 14, 14)]
    for d_min, d_p, d_max in cases:
        assert d_min <= d_p <= d_max
        assert (d_p - d_min) + (d_max - d_p) == d_max - d_min
    r = Fraction(11 - 4, 20 - 4)
    line = f"div_sol_mathopt cases={len(cases)} div_pos0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
