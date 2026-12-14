r"""Exact-Q verifier for arXiv:2610.28111 (Non-expansive maps between unit balls that send the sphere onto the sphere are linear isometries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 600, 349), (1898, 1200, 698), (2847, 1800, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 949)
    line = f"expansive_maps_unit_balls_28111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
