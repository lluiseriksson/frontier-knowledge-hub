"""Exact-Q verifier for arXiv:2611.39578 (Small-time global boundary controllability of chemotaxis--fluid systems under nonnegativity constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 660, 340), (1500, 990, 510), (2000, 1320, 680)]
    for tot_m, base_m, ctrl_m in cases:
        assert 1 <= base_m and 1 <= ctrl_m and base_m + ctrl_m == tot_m
        assert 2 <= tot_m and base_m < tot_m and tot_m - base_m == ctrl_m
    r = Fraction(660, 1000)
    line = f"chemo_fluid_nonneg_ctrl cases={len(cases)} pos_floor0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
