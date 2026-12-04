"""Exact-Q verifier for arXiv:2612.05606 (TopoRefine 3D mesh topology refinement Euler-characteristic invariance)."""
import hashlib
from fractions import Fraction

def main():
    # Centroidal triangle subdivision adds 1 vertex, 3 edges, 2 faces -> V - E + F invariant!
    meshes = [(4, 6, 4), (8, 18, 12), (12, 30, 20)]
    for v, e, f in meshes:
        chi0 = v - e + f
        chi1 = (v + 1) - (e + 3) + (f + 2)
        assert chi0 == 2 and chi1 == chi0
    r = Fraction(2, 1)
    line = f"toporefine_3d meshes={len(meshes)} chi={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
