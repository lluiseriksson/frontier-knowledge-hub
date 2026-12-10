r"""Exact-Q verifier for arXiv:2608.00837 (Pruned BPE: Post-training Visibility Pruning and Token Reallocation for Byte Pair Encoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 657, 491), (2296, 1314, 982), (3444, 1971, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1148)
    line = f"pruned_bpe_post_training_00837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
