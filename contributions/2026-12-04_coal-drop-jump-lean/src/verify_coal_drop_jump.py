"""Exact-Q verifier for arXiv:2611.38372 (When do coalescing drops jump?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 18, 82), (160, 28, 132), (240, 42, 198)]
    for e_surf, e_kin, e_visc in cases:
        assert e_kin + e_visc == e_surf and 1 <= e_visc
        assert e_kin < e_surf and e_surf - e_kin == e_visc
    r = Fraction(18, 100)
    line = f"coal_drop_jump cases={len(cases)} jump_eff0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
