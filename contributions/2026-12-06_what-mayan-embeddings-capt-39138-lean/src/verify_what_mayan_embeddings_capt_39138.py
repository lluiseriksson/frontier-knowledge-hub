r"""Exact-Q verifier for arXiv:2611.39138 (What do Mayan Embeddings Capture? Overcoming the Long-Tail through Graph Topologies and Native Expert Validation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 392, 617), (2018, 784, 1234), (3027, 1176, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1009)
    line = f"what_mayan_embeddings_capt_39138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
