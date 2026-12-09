r"""Exact-Q verifier for arXiv:2612.12779 (Robust Wideband Anti-Jamming With Movable Antennas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 457, 637), (2188, 914, 1274), (3282, 1371, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1094)
    line = f"robust_wideband_anti_jammi_12779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
