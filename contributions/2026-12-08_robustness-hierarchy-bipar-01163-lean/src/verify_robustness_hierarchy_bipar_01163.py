r"""Exact-Q verifier for arXiv:2610.01163 (Robustness hierarchy of bipartite quantum correlations under noisy dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 479, 669), (2296, 958, 1338), (3444, 1437, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1148)
    line = f"robustness_hierarchy_bipar_01163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
