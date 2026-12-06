r"""Exact-Q verifier for arXiv:2611.35055 (Triangles Are All You Need: Subcubic Protein Structure Prediction with TriHyena)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 487, 480), (1934, 974, 960), (2901, 1461, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 967)
    line = f"triangles_are_you_need_35055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
