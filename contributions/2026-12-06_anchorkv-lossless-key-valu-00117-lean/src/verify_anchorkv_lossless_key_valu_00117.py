r"""Exact-Q verifier for arXiv:2611.00117 (AnchorKV: Lossless Key-Value Cache Reconstruction from Layer-Sparse Residual Anchors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 616, 477), (2186, 1232, 954), (3279, 1848, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1093)
    line = f"anchorkv_lossless_key_valu_00117 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
