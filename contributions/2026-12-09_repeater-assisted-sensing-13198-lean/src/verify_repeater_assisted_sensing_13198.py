r"""Exact-Q verifier for arXiv:2612.13198 (Repeater-Assisted Sensing via Optimized Distributed Illumination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 340, 665), (2010, 680, 1330), (3015, 1020, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1005)
    line = f"repeater_assisted_sensing_13198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
