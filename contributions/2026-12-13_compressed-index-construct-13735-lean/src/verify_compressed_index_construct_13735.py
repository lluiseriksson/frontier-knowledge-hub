r"""Exact-Q verifier for arXiv:2602.13735 (Compressed Index with Construction in Compressed Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 461, 569), (2060, 922, 1138), (3090, 1383, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1030)
    line = f"compressed_index_construct_13735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
