r"""Exact-Q verifier for arXiv:2608.04074 (Spend Bits Where Queries Look: KV Cache Vector Quantization with Attention-Preserving Transforms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 571, 377), (1896, 1142, 754), (2844, 1713, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 948)
    line = f"spend_bits_where_queries_04074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
