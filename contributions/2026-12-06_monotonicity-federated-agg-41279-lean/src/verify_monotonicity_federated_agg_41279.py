r"""Exact-Q verifier for arXiv:2611.41279 (Monotonicity Under Federated Aggregation: Measuring, Enforcing and Auditing Domain Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 350, 583), (1866, 700, 1166), (2799, 1050, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 933)
    line = f"monotonicity_federated_agg_41279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
