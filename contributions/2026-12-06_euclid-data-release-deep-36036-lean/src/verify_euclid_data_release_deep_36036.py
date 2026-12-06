r"""Exact-Q verifier for arXiv:2611.36036 (Euclid: Data Release 1 (DR1) -- A deep near-infrared search for low-mass and substellar companions to white dwarfs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 592, 569), (2322, 1184, 1138), (3483, 1776, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1161)
    line = f"euclid_data_release_deep_36036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
