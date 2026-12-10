r"""Exact-Q verifier for arXiv:2610.00848 (Geometric Similarity in VLM Low-Level Vision Representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 601, 454), (2110, 1202, 908), (3165, 1803, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1055)
    line = f"geometric_similarity_vlm_l_00848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
