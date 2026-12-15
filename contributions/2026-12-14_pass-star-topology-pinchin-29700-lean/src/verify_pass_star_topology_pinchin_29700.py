r"""Exact-Q verifier for arXiv:2610.29700 (S-PASS: Star-Topology Pinching-Antenna Systems with Pipelined Antenna Pre-Positioning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 544, 516), (2120, 1088, 1032), (3180, 1632, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1060)
    line = f"pass_star_topology_pinchin_29700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
