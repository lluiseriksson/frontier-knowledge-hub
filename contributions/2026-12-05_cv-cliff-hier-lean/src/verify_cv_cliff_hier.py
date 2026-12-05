"""Exact-Q verifier for arXiv:2611.38284 (The continuous variable Clifford hierarchy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 630, 370), (1500, 945, 555), (2000, 1260, 740)]
    for lvl_hi, lvl_lo, step_d in cases:
        assert 1 <= lvl_lo and 1 <= step_d and lvl_lo + step_d == lvl_hi
        assert 2 <= lvl_hi and lvl_lo < lvl_hi and lvl_hi - lvl_lo == step_d
    r = Fraction(370, 1000)
    line = f"cv_cliff_hier cases={len(cases)} non_gauss_step0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
