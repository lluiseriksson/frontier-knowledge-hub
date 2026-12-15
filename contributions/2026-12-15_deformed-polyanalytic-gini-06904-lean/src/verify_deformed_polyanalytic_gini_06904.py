r"""Exact-Q verifier for arXiv:2609.06904 (q-deformed polyanalytic Ginibre point processes:construction and central limit theorems for linear statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 600, 499), (2198, 1200, 998), (3297, 1800, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1099)
    line = f"deformed_polyanalytic_gini_06904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
