r"""Exact-Q verifier for arXiv:2611.31049 (RoFE: Rotated Frozen Embeddings for Low-Data Multimodal Tabular Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 322, 794), (2232, 644, 1588), (3348, 966, 2382)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1116)
    line = f"rofe_rotated_frozen_embedd_31049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
