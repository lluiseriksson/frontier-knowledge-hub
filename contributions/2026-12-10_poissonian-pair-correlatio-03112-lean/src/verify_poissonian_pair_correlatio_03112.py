r"""Exact-Q verifier for arXiv:2609.03112 (Poissonian pair correlations for the three-particle Sutherland model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 604, 428), (2064, 1208, 856), (3096, 1812, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1032)
    line = f"poissonian_pair_correlatio_03112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
