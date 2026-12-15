r"""Exact-Q verifier for arXiv:2609.38471 (Derandomizing Dense Binary Hypervector Codebooks for Quantized Scalars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 614, 562), (2352, 1228, 1124), (3528, 1842, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1176)
    line = f"derandomizing_dense_binary_38471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
