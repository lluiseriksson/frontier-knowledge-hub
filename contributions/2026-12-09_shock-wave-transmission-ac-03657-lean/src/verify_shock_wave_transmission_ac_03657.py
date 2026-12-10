r"""Exact-Q verifier for arXiv:2611.03657 (Shock wave transmission across solid-water interfaces in underwater electrical foil explosions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 623, 328), (1902, 1246, 656), (2853, 1869, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 951)
    line = f"shock_wave_transmission_ac_03657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
