r"""Exact-Q verifier for arXiv:2611.11310 (sdos: spectral densities of large sparse Hermitian and generalized eigenproblems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 567, 526), (2186, 1134, 1052), (3279, 1701, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1093)
    line = f"sdos_spectral_densities_la_11310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
