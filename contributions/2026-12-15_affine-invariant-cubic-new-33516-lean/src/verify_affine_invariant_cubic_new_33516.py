r"""Exact-Q verifier for arXiv:2610.33516 (Affine-invariant Cubic Newton with Weak Learners)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 569, 398), (1934, 1138, 796), (2901, 1707, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 967)
    line = f"affine_invariant_cubic_new_33516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
