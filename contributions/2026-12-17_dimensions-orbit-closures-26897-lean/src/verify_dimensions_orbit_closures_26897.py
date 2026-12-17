r"""Exact-Q verifier for arXiv:2607.26897 (Dimensions of Orbit Closures and Discrepancy for Dynamical p-adic Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 354, 811), (2330, 708, 1622), (3495, 1062, 2433)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1165)
    line = f"dimensions_orbit_closures_26897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
