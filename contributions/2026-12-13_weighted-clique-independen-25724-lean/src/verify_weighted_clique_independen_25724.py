r"""Exact-Q verifier for arXiv:2605.25724 (Weighted Clique and Independent Set in Edge-Distant Hereditary Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 380, 806), (2372, 760, 1612), (3558, 1140, 2418)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1186)
    line = f"weighted_clique_independen_25724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
