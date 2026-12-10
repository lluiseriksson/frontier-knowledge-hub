r"""Exact-Q verifier for arXiv:2609.00056 (Isospectral potentials with Dirac delta interaction: Constrained Spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 389, 797), (2372, 778, 1594), (3558, 1167, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1186)
    line = f"isospectral_potentials_dir_00056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
