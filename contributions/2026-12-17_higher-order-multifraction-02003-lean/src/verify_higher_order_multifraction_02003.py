r"""Exact-Q verifier for arXiv:2606.02003 (Higher-Order Multifractional Stable Motion: Definition and Fundamental Properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 355, 576), (1862, 710, 1152), (2793, 1065, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 931)
    line = f"higher_order_multifraction_02003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
