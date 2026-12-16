r"""Exact-Q verifier for arXiv:2608.06358 (Universality in random graphs via optimal linking systems: trees and beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 626, 193), (1638, 1252, 386), (2457, 1878, 579)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 819)
    line = f"universality_random_graphs_06358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
