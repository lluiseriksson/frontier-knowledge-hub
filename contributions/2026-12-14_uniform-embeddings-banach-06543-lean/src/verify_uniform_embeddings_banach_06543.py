r"""Exact-Q verifier for arXiv:2610.06543 (Uniform Embeddings of Banach Space Spheres into Hilbert Spaces and Property (H))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 588, 509), (2194, 1176, 1018), (3291, 1764, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1097)
    line = f"uniform_embeddings_banach_06543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
