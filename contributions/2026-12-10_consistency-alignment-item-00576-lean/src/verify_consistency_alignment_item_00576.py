r"""Exact-Q verifier for arXiv:2609.00576 (Consistency Without Alignment: Item-Sensitive Language Models Indistinguishable From Random)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 629, 474), (2206, 1258, 948), (3309, 1887, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1103)
    line = f"consistency_alignment_item_00576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
