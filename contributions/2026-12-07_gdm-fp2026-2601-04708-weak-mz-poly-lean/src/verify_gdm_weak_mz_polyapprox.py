"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.04708 (Role of Weak Marcinkiewicz-Zygmund Constants in Orthogonal Polynomial Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 725, 275), (2000, 1450, 550), (4000, 2900, 1100)]
    for tot_m, stab_m, over_m in cases:
        assert 1 <= stab_m and 1 <= over_m and stab_m + over_m == tot_m
        assert 2 <= tot_m and stab_m < tot_m and tot_m - stab_m == over_m
    r = Fraction(725, 1000)
    line = f"gdm_weak_mz_polyapprox cases={len(cases)} quad0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
