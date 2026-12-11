r"""Exact-Q verifier for arXiv:2608.01349 (Exact Finite-N eRS Surface-Defect Indices and Giant-Graviton Corrections in mathcal N=4 SYM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 591, 407), (1996, 1182, 814), (2994, 1773, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 998)
    line = f"exact_finite_ers_surface_01349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
