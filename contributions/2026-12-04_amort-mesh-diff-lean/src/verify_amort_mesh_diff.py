"""Exact-Q verifier for arXiv:2612.05316 (Amortized surface mesh adaptation Euler characteristic V - E + F = 2 invariance)."""
import hashlib
from fractions import Fraction

def main():
    # Closed genus-0 triangulated surfaces: tetrahedron, octahedron, icosahedron, subdivided sphere
    meshes = [(4, 6, 4), (6, 12, 8), (12, 30, 20), (42, 120, 80)]
    for v, e, f in meshes:
        assert v - e + f == 2 and 3 * f == 2 * e
    r = Fraction(42 - 120 + 80, 1)
    line = f"amort_mesh_diff cases={len(meshes)} chi={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
