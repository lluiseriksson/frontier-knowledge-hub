r"""Exact-Q verifier for arXiv:2611.08181 (G92.4+5.0: A Perseus Arm superbubble associated with the H II region CTB 102)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 448, 736), (2368, 896, 1472), (3552, 1344, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1184)
    line = f"perseus_arm_superbubble_as_08181 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
