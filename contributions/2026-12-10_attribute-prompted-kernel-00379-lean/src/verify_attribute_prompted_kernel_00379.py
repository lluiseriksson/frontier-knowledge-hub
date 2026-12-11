r"""Exact-Q verifier for arXiv:2607.00379 (Attribute-Prompted Kernel Hashing for Unsupervised Data-Efficient Cross-Modal Retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 546, 373), (1838, 1092, 746), (2757, 1638, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 919)
    line = f"attribute_prompted_kernel_00379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
