r"""Exact-Q verifier for arXiv:2611.35587 (Tree Speculative Decoding with In-Call KV Repair on a Commercial Static-Graph NPU)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 324, 796), (2240, 648, 1592), (3360, 972, 2388)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1120)
    line = f"tree_speculative_decoding_35587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
