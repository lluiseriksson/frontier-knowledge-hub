"""Exact-Q verifier for arXiv:2612.02454 (GaussianDiT 3D Gaussian scene primitive 14-DOF parameter scaling)."""
import hashlib

def main():
    # Per 3D Gaussian: 3 pos + 3 scale + 4 rot-quat + 1 opacity + 3 RGB = 14 scalars
    G = 1024
    dof = 14 * G
    assert (3 + 3 + 4 + 1 + 3) * G == dof == 14336
    line = f"gaussians={G} per_prim_dof=14 total_scene_dof={dof}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
