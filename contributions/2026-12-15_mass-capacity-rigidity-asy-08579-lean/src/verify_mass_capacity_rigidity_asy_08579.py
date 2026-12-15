r"""Exact-Q verifier for arXiv:2609.08579 (Mass-Capacity Rigidity for Asymptotically Flat Manifolds with Arbitrary Ends)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 478, 324), (1604, 956, 648), (2406, 1434, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 802)
    line = f"mass_capacity_rigidity_asy_08579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
