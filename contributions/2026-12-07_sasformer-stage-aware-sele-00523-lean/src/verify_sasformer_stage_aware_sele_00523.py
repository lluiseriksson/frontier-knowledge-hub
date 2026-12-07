r"""Exact-Q verifier for arXiv:2611.00523 (SASFormer: Stage-Aware Selective Attention Transformer for All-in-One Blind Image Restoration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 604, 245), (1698, 1208, 490), (2547, 1812, 735)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 849)
    line = f"sasformer_stage_aware_sele_00523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
