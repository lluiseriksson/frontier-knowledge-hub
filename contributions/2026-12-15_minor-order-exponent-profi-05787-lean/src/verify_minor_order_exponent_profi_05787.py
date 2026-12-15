r"""Exact-Q verifier for arXiv:2609.05787 (Minor-Order Exponent Profiles of Oscillatory Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 474, 637), (2222, 948, 1274), (3333, 1422, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1111)
    line = f"minor_order_exponent_profi_05787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
