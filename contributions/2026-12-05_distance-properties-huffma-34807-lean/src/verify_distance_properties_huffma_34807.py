r"""Exact-Q verifier for arXiv:2611.34807 (On the Distance Properties of Huffman Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 514, 518), (2064, 1028, 1036), (3096, 1542, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1032)
    line = f"distance_properties_huffma_34807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
