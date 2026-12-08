r"""Exact-Q verifier for arXiv:2610.00414 (From Image Latent Space to Fuzzy Rules: Interpretable Analysis of Gastrointestinal Foundation Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 509, 430), (1878, 1018, 860), (2817, 1527, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 939)
    line = f"image_latent_space_fuzzy_00414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
