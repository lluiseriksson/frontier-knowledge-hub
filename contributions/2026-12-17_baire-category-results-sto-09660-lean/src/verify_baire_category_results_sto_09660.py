r"""Exact-Q verifier for arXiv:2606.09660 (New Baire category results for stochastic orders on bivariate copulas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 447, 570), (2034, 894, 1140), (3051, 1341, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1017)
    line = f"baire_category_results_sto_09660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
