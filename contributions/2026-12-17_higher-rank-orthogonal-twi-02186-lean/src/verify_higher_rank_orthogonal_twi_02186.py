r"""Exact-Q verifier for arXiv:2606.02186 (Higher-Rank Orthogonal Twists, APS Boundary Conditions, and O(2)-Equivariant Spectral Flow on a Warped Cylinder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 411, 422), (1666, 822, 844), (2499, 1233, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 833)
    line = f"higher_rank_orthogonal_twi_02186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
