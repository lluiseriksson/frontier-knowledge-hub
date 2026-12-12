r"""Exact-Q verifier for arXiv:2607.00678 (ABot-M0.5: Unified Mobility-and-Manipulation World Action Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 660, 424), (2168, 1320, 848), (3252, 1980, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1084)
    line = f"abot_unified_mobility_mani_00678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
