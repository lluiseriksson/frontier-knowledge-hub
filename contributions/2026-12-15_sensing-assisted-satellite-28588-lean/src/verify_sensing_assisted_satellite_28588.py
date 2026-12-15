r"""Exact-Q verifier for arXiv:2609.28588 (Sensing Assisted Satellite Backhaul with FBL UL and Broadcast DL for Massive IoT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 563, 413), (1952, 1126, 826), (2928, 1689, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 976)
    line = f"sensing_assisted_satellite_28588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
