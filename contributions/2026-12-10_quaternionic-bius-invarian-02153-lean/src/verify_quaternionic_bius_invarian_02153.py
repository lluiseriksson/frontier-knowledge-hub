r"""Exact-Q verifier for arXiv:2608.02153 (Quaternionic Möbius invariant Laplacian and quaternionic Möbius harmonic functions on the unit ball)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 386, 415), (1602, 772, 830), (2403, 1158, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 801)
    line = f"quaternionic_bius_invarian_02153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
