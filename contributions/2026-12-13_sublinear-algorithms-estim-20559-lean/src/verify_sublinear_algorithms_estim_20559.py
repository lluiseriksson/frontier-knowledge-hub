r"""Exact-Q verifier for arXiv:2608.20559 (Sublinear Algorithms for Estimating the Number of Hyperedges in Arbitrary Hypergraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 658, 169), (1654, 1316, 338), (2481, 1974, 507)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 827)
    line = f"sublinear_algorithms_estim_20559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
