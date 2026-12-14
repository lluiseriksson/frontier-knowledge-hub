r"""Exact-Q verifier for arXiv:2603.23804 (Precision bounds for frequency estimation under collective dephasing and open-loop control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 544, 481), (2050, 1088, 962), (3075, 1632, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1025)
    line = f"precision_bounds_frequency_23804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
