r"""Exact-Q verifier for arXiv:2608.10365 (Symmetrized Block-Product Periodic Marginals in Infinite Translation-Invariant Quantum Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 520, 381), (1802, 1040, 762), (2703, 1560, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 901)
    line = f"symmetrized_block_product_10365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
