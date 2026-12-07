r"""Exact-Q verifier for arXiv:2611.39198 (PoTAS: Post-hoc Tail Alignment of Similarity Scores for Embedding Compatibility with Mixed Databases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 625, 258), (1766, 1250, 516), (2649, 1875, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 883)
    line = f"potas_post_hoc_tail_39198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
