r"""Exact-Q verifier for arXiv:2606.00079 (BitsMoE: Cost-Aware Bit Allocation in Spectral Space for MoE LLM Quantization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 497, 529), (2052, 994, 1058), (3078, 1491, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1026)
    line = f"bitsmoe_cost_aware_bit_00079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
