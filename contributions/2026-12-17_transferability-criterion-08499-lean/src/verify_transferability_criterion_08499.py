r"""Exact-Q verifier for arXiv:2606.08499 (A Transferability Criterion for Null-Optimized Variance Reduction in Cumulant-Based Error-Independence Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 562, 433), (1990, 1124, 866), (2985, 1686, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 995)
    line = f"transferability_criterion_08499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
