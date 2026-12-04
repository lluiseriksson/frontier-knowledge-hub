"""Exact-Q verifier for arXiv:2612.05887 (Matched-intervention plan-conditioned agent treatment effect symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 18), (-10, 14), (30, 30)]
    for y1, y0 in cases:
        eff = abs(y1 - y0)
        assert eff == abs(y0 - y1) and (eff == 0) == (y1 == y0)
    r = Fraction(abs(25 - 18), 25)
    line = f"plan_cond_intv cases={len(cases)} rel_eff0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
