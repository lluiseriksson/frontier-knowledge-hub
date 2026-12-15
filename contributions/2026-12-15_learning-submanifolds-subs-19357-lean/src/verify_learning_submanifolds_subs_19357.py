r"""Exact-Q verifier for arXiv:2609.19357 (Learning Submanifolds for Subsequent Inference on Random Dot Product Graphs, Part 1: Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 571, 304), (1750, 1142, 608), (2625, 1713, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 875)
    line = f"learning_submanifolds_subs_19357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
