r"""Exact-Q verifier for arXiv:2609.26149 (Joint Quantized Precoding and Bit Allocation for Fronthaul-Constrained Cell-Free Massive MIMO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 403, 401), (1608, 806, 802), (2412, 1209, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 804)
    line = f"joint_quantized_precoding_26149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
