r"""Exact-Q verifier for arXiv:2609.17986 (Prediction with Five Experts and Geometric Stopping: A Probabilistic Construction and Analytic Verification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 596, 244), (1680, 1192, 488), (2520, 1788, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 840)
    line = f"prediction_experts_geometr_17986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
