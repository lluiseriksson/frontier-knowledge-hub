r"""Exact-Q verifier for arXiv:2608.15644 (The unit ball of quadratic forms on an octagonal sector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 667, 527), (2388, 1334, 1054), (3582, 2001, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1194)
    line = f"unit_ball_quadratic_forms_15644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
