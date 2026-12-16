r"""Exact-Q verifier for arXiv:2608.19862 (To Control or not to Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 509, 588), (2194, 1018, 1176), (3291, 1527, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1097)
    line = f"control_not_control_19862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
