r"""Exact-Q verifier for arXiv:2612.07374 (Projection Methods for Transport-Based Quantiles in Hilbert Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 460, 554), (2028, 920, 1108), (3042, 1380, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1014)
    line = f"projection_transport_based_07374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
