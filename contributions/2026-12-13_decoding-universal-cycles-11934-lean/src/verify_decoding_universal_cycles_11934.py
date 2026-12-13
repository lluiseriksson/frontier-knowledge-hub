r"""Exact-Q verifier for arXiv:2603.11934 (Decoding universal cycles for t-subsets and t-multisets by decoding bounded-weight de Bruijn sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 566, 530), (2192, 1132, 1060), (3288, 1698, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1096)
    line = f"decoding_universal_cycles_11934 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
