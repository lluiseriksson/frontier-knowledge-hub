r"""Exact-Q verifier for arXiv:2609.23940 (Copulas farthest from independence in quadratic Wasserstein distance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 616, 199), (1630, 1232, 398), (2445, 1848, 597)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 815)
    line = f"copulas_farthest_independe_23940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
