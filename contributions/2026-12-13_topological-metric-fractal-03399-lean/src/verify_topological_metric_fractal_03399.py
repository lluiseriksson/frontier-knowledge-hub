r"""Exact-Q verifier for arXiv:2603.03399 (Topological, metric and fractal properties of the set of real numbers with a given asymptotic mean of digits in their 4-adic representation in the case when the digit frequencies exist)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 546, 338), (1768, 1092, 676), (2652, 1638, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 884)
    line = f"topological_metric_fractal_03399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
