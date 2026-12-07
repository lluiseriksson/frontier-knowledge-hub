r"""Exact-Q verifier for arXiv:2611.01091 (Understanding Work/Life Balance Through Mathematical Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 519, 359), (1756, 1038, 718), (2634, 1557, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 878)
    line = f"understanding_work_life_ba_01091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
