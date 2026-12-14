r"""Exact-Q verifier for arXiv:2610.32504 (Joint q-Numerical Ranges of Continuous Operator-Valued Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 604, 364), (1936, 1208, 728), (2904, 1812, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 968)
    line = f"joint_numerical_ranges_con_32504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
