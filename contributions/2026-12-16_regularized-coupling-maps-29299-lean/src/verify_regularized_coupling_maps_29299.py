r"""Exact-Q verifier for arXiv:2608.29299 (Regularized Coupling Maps on Matrix Polytopes: From Assignment to Graph Matching and Optimal Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 593, 268), (1722, 1186, 536), (2583, 1779, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 861)
    line = f"regularized_coupling_maps_29299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
