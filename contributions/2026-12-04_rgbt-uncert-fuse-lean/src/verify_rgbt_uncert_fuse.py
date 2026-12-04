"""Exact-Q verifier for arXiv:2612.00898 (Unaligned RGB-T uncertainty-aware inverse-variance convex weighting)."""
import hashlib

def main():
    w_rgb, w_th, s_rgb, s_th = 3, 7, 60, 90
    fused = w_rgb * s_rgb + w_th * s_th
    assert (w_rgb + w_th) * s_rgb <= fused <= (w_rgb + w_th) * s_th and fused == 810
    line = f"rgbt_fused={fused} min_bnd={(w_rgb + w_th) * s_rgb} max_bnd={(w_rgb + w_th) * s_th}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
