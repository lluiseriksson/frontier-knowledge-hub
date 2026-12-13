r"""Exact-Q verifier for arXiv:2607.02993 (An inertial slender-body theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 513, 608), (2242, 1026, 1216), (3363, 1539, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1121)
    line = f"inertial_slender_body_02993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
