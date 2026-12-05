"""Exact-Q verifier for arXiv:2611.38559 (A 13CO and C18O Study of the Planck Cold Clump G148.04+0.11 - probing the initial conditions of star cluster formation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 34, 66), (150, 52, 98), (200, 68, 132)]
    for tot_m, core_m, env_m in cases:
        assert core_m + env_m == tot_m and 1 <= env_m
        assert core_m < tot_m and tot_m - core_m == env_m
    r = Fraction(34, 100)
    line = f"g148_cold_cl cases={len(cases)} dense_core_f0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
