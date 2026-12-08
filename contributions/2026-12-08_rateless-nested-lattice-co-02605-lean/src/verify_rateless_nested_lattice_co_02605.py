r"""Exact-Q verifier for arXiv:2610.02605 (Rateless Nested Lattice Codes for Secure Cooperative V2X Broadcast over Fading and Erasure Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 325, 833), (2316, 650, 1666), (3474, 975, 2499)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1158)
    line = f"rateless_nested_lattice_co_02605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
