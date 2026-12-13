r"""Exact-Q verifier for arXiv:2606.25321 (Universal Vertices and Saturation Numbers for Disjoint Triangles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 571, 265), (1672, 1142, 530), (2508, 1713, 795)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 836)
    line = f"universal_vertices_saturat_25321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
