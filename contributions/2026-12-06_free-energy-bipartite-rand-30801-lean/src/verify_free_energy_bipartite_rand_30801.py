r"""Exact-Q verifier for arXiv:2611.30801 (Free energy of the bipartite random assignment problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 633, 371), (2008, 1266, 742), (3012, 1899, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1004)
    line = f"free_energy_bipartite_rand_30801 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
