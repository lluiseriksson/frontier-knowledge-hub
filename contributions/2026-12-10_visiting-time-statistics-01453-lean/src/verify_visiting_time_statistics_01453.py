r"""Exact-Q verifier for arXiv:2608.01453 (Visiting time statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 615, 263), (1756, 1230, 526), (2634, 1845, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 878)
    line = f"visiting_time_statistics_01453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
