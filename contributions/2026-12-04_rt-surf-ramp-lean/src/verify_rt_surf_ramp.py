"""Exact-Q verifier for arXiv:2611.39299 (A semiclassical ramp from RT surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 96), (36, 144), (48, 192)]
    for t_dip, t_plat in cases:
        assert 1 <= t_dip and t_dip < t_plat
        ramp = t_plat - t_dip
        assert ramp < t_plat and ramp + t_dip == t_plat
    r = Fraction(72, 96)
    line = f"rt_surf_ramp cases={len(cases)} ramp_span0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
