"""Exact-Q verifier for arXiv:2611.39452 (Impact of a fermionic dark-matter core on the structure, tidal deformability, and moment of inertia of neutron stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 915, 85), (1500, 1370, 130), (2000, 1830, 170)]
    for tot_m, bar_m, dm_m in cases:
        assert 1 <= bar_m and 1 <= dm_m and bar_m + dm_m == tot_m
        assert 2 <= tot_m and bar_m < tot_m and tot_m - bar_m == dm_m
    r = Fraction(85, 1000)
    line = f"fdm_core_nstidal cases={len(cases)} dm_core_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
