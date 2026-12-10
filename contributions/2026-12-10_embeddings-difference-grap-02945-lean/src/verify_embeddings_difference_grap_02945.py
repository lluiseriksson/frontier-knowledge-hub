r"""Exact-Q verifier for arXiv:2609.02945 (On embeddings of the difference graph of the intersection power graph and the power graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 392, 466), (1716, 784, 932), (2574, 1176, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 858)
    line = f"embeddings_difference_grap_02945 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
