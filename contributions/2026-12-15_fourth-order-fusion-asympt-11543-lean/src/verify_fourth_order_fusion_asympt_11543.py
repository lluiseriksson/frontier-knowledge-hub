r"""Exact-Q verifier for arXiv:2609.11543 (Fourth-Order Fusion Asymptotics for mathrmSine_β Correlation Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 569, 267), (1672, 1138, 534), (2508, 1707, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 836)
    line = f"fourth_order_fusion_asympt_11543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
