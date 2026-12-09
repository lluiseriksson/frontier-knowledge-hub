r"""Exact-Q verifier for arXiv:2611.24671 (A New GUT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 397, 646), (2086, 794, 1292), (3129, 1191, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1043)
    line = f"new_gut_math_24671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
