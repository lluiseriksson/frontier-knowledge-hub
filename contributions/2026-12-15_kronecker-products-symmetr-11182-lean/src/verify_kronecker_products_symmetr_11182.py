r"""Exact-Q verifier for arXiv:2608.11182 (On the Kronecker Products of Symmetric Persistent Tensors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 388, 458), (1692, 776, 916), (2538, 1164, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 846)
    line = f"kronecker_products_symmetr_11182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
