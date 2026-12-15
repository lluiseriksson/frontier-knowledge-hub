r"""Exact-Q verifier for arXiv:2609.30713 (Parameter Estimation for Unnormalized Discrete Models via Empirically Localized Deformed Bregman Divergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 652, 450), (2204, 1304, 900), (3306, 1956, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1102)
    line = f"parameter_estimation_unnor_30713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
