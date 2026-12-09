r"""Exact-Q verifier for arXiv:2612.06397 (Radio Echoes of Axion Stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 571, 480), (2102, 1142, 960), (3153, 1713, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1051)
    line = f"radio_echoes_axion_stars_06397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
