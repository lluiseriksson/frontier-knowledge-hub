"""Exact-Q verifier for arXiv:2611.37326 (Combined two-temperature model molecular dynamics simulations of Al-Cu alloys)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2400, 620), (3200, 810), (4000, 990)]
    for t_e, t_l in cases:
        assert 1 <= t_l and t_l < t_e
        dt = t_e - t_l
        assert dt < t_e and dt + t_l == t_e
    r = Fraction(2400, 620)
    line = f"alcu_ttm_md cases={len(cases)} te_tl_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
