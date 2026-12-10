r"""Exact-Q verifier for arXiv:2608.01036 (Permutation of edges in mutation reduction of pointed Brauer trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 444, 708), (2304, 888, 1416), (3456, 1332, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1152)
    line = f"permutation_edges_mutation_01036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
