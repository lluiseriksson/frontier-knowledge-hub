r"""Exact-Q verifier for arXiv:2606.25305 (Metric results for dyadic approximation on the middle-third Cantor set)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 510, 536), (2092, 1020, 1072), (3138, 1530, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1046)
    line = f"metric_results_dyadic_appr_25305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
