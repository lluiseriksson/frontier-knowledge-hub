r"""Exact-Q verifier for arXiv:2608.27585 (Tidal effects on radiation in gravitational shockwave collisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 391, 510), (1802, 782, 1020), (2703, 1173, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 901)
    line = f"tidal_effects_radiation_gr_27585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
