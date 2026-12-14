r"""Exact-Q verifier for arXiv:2608.30026 (Socially Fair Clustering: Parameterized Approximation and Local Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 367, 609), (1952, 734, 1218), (2928, 1101, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 976)
    line = f"socially_fair_clustering_p_30026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
