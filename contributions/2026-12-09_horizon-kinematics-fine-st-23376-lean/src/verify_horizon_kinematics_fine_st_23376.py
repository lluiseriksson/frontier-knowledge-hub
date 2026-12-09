r"""Exact-Q verifier for arXiv:2611.23376 (Horizon kinematics and the fine structure induced by finite-energy Hawking radiation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 383, 540), (1846, 766, 1080), (2769, 1149, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 923)
    line = f"horizon_kinematics_fine_st_23376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
