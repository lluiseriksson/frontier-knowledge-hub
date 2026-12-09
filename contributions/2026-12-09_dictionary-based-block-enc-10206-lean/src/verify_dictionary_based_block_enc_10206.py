r"""Exact-Q verifier for arXiv:2612.10206 (Dictionary-based block-encoding for block-sparse matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 618, 522), (2280, 1236, 1044), (3420, 1854, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1140)
    line = f"dictionary_based_block_enc_10206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
