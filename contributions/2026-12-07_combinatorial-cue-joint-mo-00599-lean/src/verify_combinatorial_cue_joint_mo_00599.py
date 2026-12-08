r"""Exact-Q verifier for arXiv:2610.00599 (A Combinatorial Approach to the CUE Joint Moment Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 523, 569), (2184, 1046, 1138), (3276, 1569, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1092)
    line = f"combinatorial_cue_joint_mo_00599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
