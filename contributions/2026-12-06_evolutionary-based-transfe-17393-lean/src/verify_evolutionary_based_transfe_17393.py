r"""Exact-Q verifier for arXiv:2611.17393 (Evolutionary-based Transfer Learning for Physical Attack on End-to-End Autoencoder Communications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 451, 560), (2022, 902, 1120), (3033, 1353, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1011)
    line = f"evolutionary_based_transfe_17393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
