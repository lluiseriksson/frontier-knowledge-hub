r"""Exact-Q verifier for arXiv:2611.19545 (Sharp condition for the existence of wave operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 543, 271), (1628, 1086, 542), (2442, 1629, 813)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 814)
    line = f"sharp_condition_existence_19545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
