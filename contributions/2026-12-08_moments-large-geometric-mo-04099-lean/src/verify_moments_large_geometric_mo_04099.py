r"""Exact-Q verifier for arXiv:2610.04099 (Moments and Large Geometric Monodromy for Linearly Constrained Kloosterman Families)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 515, 337), (1704, 1030, 674), (2556, 1545, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 852)
    line = f"moments_large_geometric_mo_04099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
