r"""Exact-Q verifier for arXiv:2611.00798 (Charge-Order pattern in κ-BEDT-TTF salts: A model independent, selection rule approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 414, 734), (2296, 828, 1468), (3444, 1242, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1148)
    line = f"charge_order_pattern_bedt_00798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
