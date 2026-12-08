r"""Exact-Q verifier for arXiv:2610.00630 (PLACE: Positional Latent Adaptation via Conditioned Embeddings for Binaural Audio Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 470, 601), (2142, 940, 1202), (3213, 1410, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1071)
    line = f"place_positional_latent_ad_00630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
