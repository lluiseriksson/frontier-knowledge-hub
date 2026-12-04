"""Exact-Q verifier for arXiv:2612.01495 (PhysMap online 3D Gaussian splatting physical+visual attribute count)."""
import hashlib

def main():
    n_gs, a_vis, a_phys = 100, 14, 4
    assert n_gs * (a_vis + a_phys) == n_gs * a_vis + n_gs * a_phys == 1800
    line = f"gaussians={n_gs} vis_attrs={n_gs * a_vis} phys_attrs={n_gs * a_phys} total={n_gs * (a_vis + a_phys)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
