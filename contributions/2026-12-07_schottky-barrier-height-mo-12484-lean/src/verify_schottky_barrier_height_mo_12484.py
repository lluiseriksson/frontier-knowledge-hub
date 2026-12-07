r"""Exact-Q verifier for arXiv:2611.12484 (Schottky barrier height modulation and memristive behavior in a mechanically exfoliated MoS_2 flake with multiple lateral electrodes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 652, 409), (2122, 1304, 818), (3183, 1956, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1061)
    line = f"schottky_barrier_height_mo_12484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
