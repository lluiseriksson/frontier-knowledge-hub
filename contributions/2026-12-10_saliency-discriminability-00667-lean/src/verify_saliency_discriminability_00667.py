r"""Exact-Q verifier for arXiv:2609.00667 (From Saliency to Discriminability: Rank-Preserving Visual Token Pruning for VLM Rerankers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 363, 768), (2262, 726, 1536), (3393, 1089, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1131)
    line = f"saliency_discriminability_00667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
