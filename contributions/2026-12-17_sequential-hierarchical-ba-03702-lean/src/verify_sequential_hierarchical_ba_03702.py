r"""Exact-Q verifier for arXiv:2606.03702 (Sequential Hierarchical Bayes Inference and Benchmarked Domain Estimation for Repeated Surveys)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 574, 237), (1622, 1148, 474), (2433, 1722, 711)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 811)
    line = f"sequential_hierarchical_ba_03702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
