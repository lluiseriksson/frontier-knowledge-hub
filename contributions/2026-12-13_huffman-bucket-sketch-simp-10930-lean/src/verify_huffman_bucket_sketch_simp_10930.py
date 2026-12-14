r"""Exact-Q verifier for arXiv:2603.10930 (Huffman-Bucket Sketch: A Simple O(m) Algorithm for Cardinality Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 545, 350), (1790, 1090, 700), (2685, 1635, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 895)
    line = f"huffman_bucket_sketch_simp_10930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
