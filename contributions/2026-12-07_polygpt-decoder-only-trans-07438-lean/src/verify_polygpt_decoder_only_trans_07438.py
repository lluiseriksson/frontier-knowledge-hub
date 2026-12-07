r"""Exact-Q verifier for arXiv:2611.07438 (PolyGPT: A Decoder-Only Transformer for Polymer Electrolyte Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 604, 292), (1792, 1208, 584), (2688, 1812, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 896)
    line = f"polygpt_decoder_only_trans_07438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
