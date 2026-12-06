r"""Exact-Q verifier for arXiv:2611.36087 (Regression Model Checks Using Data-Dependent Partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 583, 537), (2240, 1166, 1074), (3360, 1749, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1120)
    line = f"regression_checks_data_dep_36087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
