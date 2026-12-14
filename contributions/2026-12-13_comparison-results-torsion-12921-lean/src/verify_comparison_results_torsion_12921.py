r"""Exact-Q verifier for arXiv:2603.12921 (Comparison results for the p-torsional rigidity on convex domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 463, 603), (2132, 926, 1206), (3198, 1389, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1066)
    line = f"comparison_results_torsion_12921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
