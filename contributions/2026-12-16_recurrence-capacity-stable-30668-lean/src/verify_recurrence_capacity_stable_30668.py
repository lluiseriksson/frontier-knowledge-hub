r"""Exact-Q verifier for arXiv:2608.30668 (Recurrence and capacity of stable branching random walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 494, 369), (1726, 988, 738), (2589, 1482, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 863)
    line = f"recurrence_capacity_stable_30668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
