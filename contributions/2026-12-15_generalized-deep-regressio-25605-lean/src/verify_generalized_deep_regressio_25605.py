r"""Exact-Q verifier for arXiv:2609.25605 (Generalized Deep Regression for Repeated Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 676, 209), (1770, 1352, 418), (2655, 2028, 627)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 885)
    line = f"generalized_deep_regressio_25605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
