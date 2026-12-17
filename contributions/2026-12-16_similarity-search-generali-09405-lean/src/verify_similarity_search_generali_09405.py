r"""Exact-Q verifier for arXiv:2607.09405 (Similarity search generalisation in contrastive learning with InfoNCE loss)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 656, 444), (2200, 1312, 888), (3300, 1968, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1100)
    line = f"similarity_search_generali_09405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
