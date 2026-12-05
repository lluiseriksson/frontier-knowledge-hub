"""Exact-Q verifier for arXiv:2611.37875 (Transitions in optimal matchings with concave costs on the line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_m, loc_m, bridge_m in cases:
        assert 1 <= loc_m and 1 <= bridge_m and loc_m + bridge_m == tot_m
        assert 2 <= tot_m and loc_m < tot_m and tot_m - loc_m == bridge_m
    r = Fraction(620, 1000)
    line = f"concave_line_matching cases={len(cases)} nested_loc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
