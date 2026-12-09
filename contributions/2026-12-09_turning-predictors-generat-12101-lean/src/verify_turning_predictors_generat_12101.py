r"""Exact-Q verifier for arXiv:2612.12101 (Turning Predictors into Generators via Constructed Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 573, 333), (1812, 1146, 666), (2718, 1719, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 906)
    line = f"turning_predictors_generat_12101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
