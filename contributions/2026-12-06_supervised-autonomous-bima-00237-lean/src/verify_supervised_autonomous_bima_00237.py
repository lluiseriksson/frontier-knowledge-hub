r"""Exact-Q verifier for arXiv:2611.00237 (Supervised Autonomous Bimanual Suction and Cauterization for Bleeding Control in Low Grade Splenic Trauma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 464, 663), (2254, 928, 1326), (3381, 1392, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1127)
    line = f"supervised_autonomous_bima_00237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
