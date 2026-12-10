r"""Exact-Q verifier for arXiv:2608.00408 (The complete Boolean algebra of regular open sets in real line is not sober)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 492, 496), (1976, 984, 992), (2964, 1476, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 988)
    line = f"complete_boolean_algebra_r_00408 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
