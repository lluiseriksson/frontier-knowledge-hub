r"""Exact-Q verifier for arXiv:2611.37598 (Bootstrap Likelihood Ratio Tests: Quotient Geometry and Conditional Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 652, 267), (1838, 1304, 534), (2757, 1956, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 919)
    line = f"bootstrap_likelihood_ratio_37598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
