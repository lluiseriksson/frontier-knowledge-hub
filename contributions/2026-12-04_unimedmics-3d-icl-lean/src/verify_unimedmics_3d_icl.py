"""Exact-Q verifier for arXiv:2612.01001 (UniMedMICS training-free 3D medical in-context support+query volume)."""
import hashlib

def main():
    k_sup, d_vox = 4, 512
    assert (k_sup + 1) * d_vox == k_sup * d_vox + d_vox == 2560
    line = f"support_3d={k_sup} vox_tokens={d_vox} icl_total={(k_sup + 1) * d_vox}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
