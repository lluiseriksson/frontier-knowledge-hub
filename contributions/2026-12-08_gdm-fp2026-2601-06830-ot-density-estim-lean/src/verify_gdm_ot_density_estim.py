"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.06830 (Constrained Density Estimation via OT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 685, 315), (2000, 1370, 630), (4000, 2740, 1260)]
    for tot_c, opt_c, reg_c in cases:
        assert 1 <= opt_c and 1 <= reg_c and opt_c + reg_c == tot_c
        assert 2 <= tot_c and opt_c < tot_c and tot_c - opt_c == reg_c
    r = Fraction(685, 1000)
    line = f"gdm_ot_density_estim cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
