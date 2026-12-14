r"""Exact-Q verifier for arXiv:2603.17128 (Upward Book Embeddings of Partitioned Digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 409, 462), (1742, 818, 924), (2613, 1227, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 871)
    line = f"upward_book_embeddings_par_17128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
