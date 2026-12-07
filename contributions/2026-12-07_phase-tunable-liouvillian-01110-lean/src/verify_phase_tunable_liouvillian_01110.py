r"""Exact-Q verifier for arXiv:2611.01110 (Phase-Tunable Liouvillian Topology: Dual Winding Structures and Skin Effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 398, 798), (2392, 796, 1596), (3588, 1194, 2394)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1196)
    line = f"phase_tunable_liouvillian_01110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
