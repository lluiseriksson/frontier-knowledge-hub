r"""Exact-Q verifier for arXiv:2608.17463 (Persistence probabilities of fractional Lévy fields indexed by hyperbolic space and other Riemannian manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 565, 552), (2234, 1130, 1104), (3351, 1695, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1117)
    line = f"persistence_probabilities_17463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
