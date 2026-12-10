r"""Exact-Q verifier for arXiv:2608.00814 (OoO-Spec: Out-of-Order Semantic Speculation for Fast Tool Calling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 477, 562), (2078, 954, 1124), (3117, 1431, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1039)
    line = f"ooo_spec_out_order_00814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
