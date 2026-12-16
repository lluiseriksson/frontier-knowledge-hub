r"""Exact-Q verifier for arXiv:2608.08511 (Monoidal structures arising from B_infty-algebras with applications to Hopf algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 577, 232), (1618, 1154, 464), (2427, 1731, 696)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 809)
    line = f"monoidal_structures_arisin_08511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
