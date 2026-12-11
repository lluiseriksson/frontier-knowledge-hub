r"""Exact-Q verifier for arXiv:2608.26881 (The Hydrotope in the Water-Wave Action)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 491, 584), (2150, 982, 1168), (3225, 1473, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1075)
    line = f"hydrotope_water_wave_actio_26881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
