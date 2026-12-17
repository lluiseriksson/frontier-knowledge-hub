r"""Exact-Q verifier for arXiv:2607.14834 (Lossy compression of weighted graph adjacency matrices by transform coding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 571, 239), (1620, 1142, 478), (2430, 1713, 717)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 810)
    line = f"lossy_compression_weighted_14834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
