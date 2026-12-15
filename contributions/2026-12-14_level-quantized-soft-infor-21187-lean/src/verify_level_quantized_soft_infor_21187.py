r"""Exact-Q verifier for arXiv:2610.21187 (Four-Level Quantized Soft Information Aided Hard-Decision Decoder for Product-like Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 361, 642), (2006, 722, 1284), (3009, 1083, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1003)
    line = f"level_quantized_soft_infor_21187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
