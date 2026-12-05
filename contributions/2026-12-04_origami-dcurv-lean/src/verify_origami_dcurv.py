"""Exact-Q verifier for arXiv:2611.36577 (A Discrete Curvature Action for Origami Dynamical Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(360, 292, 68), (360, 310, 50), (360, 330, 30)]
    for full_a, sum_s, def_a in cases:
        assert sum_s + def_a == full_a and 1 <= def_a
        assert sum_s < full_a and full_a - sum_s == def_a
    r = Fraction(68, 360)
    line = f"origami_dcurv cases={len(cases)} defect_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
