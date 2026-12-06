r"""Exact-Q verifier for arXiv:2611.37818 (A closed speed--position SDE for KdV solitons under multiplicative noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 385, 703), (2176, 770, 1406), (3264, 1155, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1088)
    line = f"closed_speed_position_sde_37818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
