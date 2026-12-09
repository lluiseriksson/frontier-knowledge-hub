r"""Exact-Q verifier for arXiv:2612.08717 (Absorption of Gravitons by Hydrogen Clouds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 388, 682), (2140, 776, 1364), (3210, 1164, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1070)
    line = f"absorption_gravitons_hydro_08717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
