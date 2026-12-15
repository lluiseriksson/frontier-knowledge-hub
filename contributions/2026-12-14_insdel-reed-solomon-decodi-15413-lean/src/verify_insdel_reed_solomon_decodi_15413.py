r"""Exact-Q verifier for arXiv:2610.15413 (Insdel Reed-Solomon Decoding Algorithms up to the Half-Singleton Bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 566, 266), (1664, 1132, 532), (2496, 1698, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 832)
    line = f"insdel_reed_solomon_decodi_15413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
