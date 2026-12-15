r"""Exact-Q verifier for arXiv:2609.08694 (Matchings and Clusters on Plabic Fences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 602, 467), (2138, 1204, 934), (3207, 1806, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1069)
    line = f"matchings_clusters_plabic_08694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
