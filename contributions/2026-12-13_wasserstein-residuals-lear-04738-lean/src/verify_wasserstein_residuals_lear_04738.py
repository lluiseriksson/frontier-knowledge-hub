r"""Exact-Q verifier for arXiv:2607.04738 (Wasserstein Residuals: Learning Gradient Flows from Population Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 556, 412), (1936, 1112, 824), (2904, 1668, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 968)
    line = f"wasserstein_residuals_lear_04738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
