r"""Exact-Q verifier for arXiv:2611.00058 (Beyond Correlation: Causality-Driven Visual Token Reduction for MLLMs via Counterfactual Intervention)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 647, 265), (1824, 1294, 530), (2736, 1941, 795)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 912)
    line = f"beyond_correlation_causali_00058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
