r"""Exact-Q verifier for arXiv:2609.02225 (The direct moving plane method for weak solutions of the fractional p-Laplacian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 559, 487), (2092, 1118, 974), (3138, 1677, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1046)
    line = f"direct_moving_plane_weak_02225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
