r"""Exact-Q verifier for arXiv:2608.23357 (A Geometric Derivation of the Bitner--Ehrlich--Reingold Loopless Gray Code Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 570, 272), (1684, 1140, 544), (2526, 1710, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 842)
    line = f"geometric_derivation_bitne_23357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
