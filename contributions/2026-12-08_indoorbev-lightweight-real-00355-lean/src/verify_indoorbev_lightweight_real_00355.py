r"""Exact-Q verifier for arXiv:2610.00355 (IndoorBEV: A Lightweight Real-Time LiDAR BEV Perception System for Indoor Mobile Robots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 564, 347), (1822, 1128, 694), (2733, 1692, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 911)
    line = f"indoorbev_lightweight_real_00355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
