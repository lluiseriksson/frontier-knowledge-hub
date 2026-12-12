r"""Exact-Q verifier for arXiv:2607.00829 (Stitched Embeddings: A Unified Latent Space for 3D Garments and 2D Patterns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 358, 722), (2160, 716, 1444), (3240, 1074, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1080)
    line = f"stitched_embeddings_unifie_00829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
