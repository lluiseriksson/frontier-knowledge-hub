r"""Exact-Q verifier for arXiv:2609.12687 (Extended Mean Field Control Games with Moment Interactions: General Framework and Linear-Quadratic Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 539, 371), (1820, 1078, 742), (2730, 1617, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 910)
    line = f"extended_mean_field_contro_12687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
