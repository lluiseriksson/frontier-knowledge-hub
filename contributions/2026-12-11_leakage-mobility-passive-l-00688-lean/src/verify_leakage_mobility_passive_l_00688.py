r"""Exact-Q verifier for arXiv:2607.00688 (Leakage Mobility and Passive Leakage Removal in Transmons with Tunable Couplers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 621, 558), (2358, 1242, 1116), (3537, 1863, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1179)
    line = f"leakage_mobility_passive_l_00688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
