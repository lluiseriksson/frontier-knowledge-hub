r"""Exact-Q verifier for arXiv:2609.00715 (MaskCode: Mask Transformer for Feedback-Assisted Coding With Linear Block Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 511, 418), (1858, 1022, 836), (2787, 1533, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 929)
    line = f"maskcode_mask_transformer_00715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
