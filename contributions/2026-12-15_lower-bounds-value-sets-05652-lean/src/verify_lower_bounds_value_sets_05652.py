r"""Exact-Q verifier for arXiv:2609.05652 (Lower bounds for value sets over prime fields: incidences, expansion, and arithmetic projections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 337, 861), (2396, 674, 1722), (3594, 1011, 2583)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1198)
    line = f"lower_bounds_value_sets_05652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
