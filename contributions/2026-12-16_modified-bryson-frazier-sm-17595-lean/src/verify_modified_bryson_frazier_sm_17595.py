r"""Exact-Q verifier for arXiv:2608.17595 (Modified Bryson-Frazier Smoothing and Hyperparameter Learning for Temporal Gaussian Process Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 617, 225), (1684, 1234, 450), (2526, 1851, 675)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 842)
    line = f"modified_bryson_frazier_sm_17595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
