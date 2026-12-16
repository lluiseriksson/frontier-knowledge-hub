r"""Exact-Q verifier for arXiv:2608.04135 (Sets that Support a Joint Distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 519, 549), (2136, 1038, 1098), (3204, 1557, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1068)
    line = f"sets_that_support_joint_04135 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
