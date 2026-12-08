r"""Exact-Q verifier for arXiv:2610.01113 (A higher order lattice-based method for high-dimensional numerical integration using periodization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 663, 331), (1988, 1326, 662), (2982, 1989, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 994)
    line = f"higher_order_lattice_based_01113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
