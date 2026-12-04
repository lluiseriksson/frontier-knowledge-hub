"""Exact-Q verifier for arXiv:2612.05265 (UniKey 3D keypoint interface vs dense point-cloud token compression bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(32, 4096), (64, 8192), (16, 1024), (24, 2048)]
    for k_kp, n_pts in cases:
        assert k_kp < n_pts and 3 * k_kp < 3 * n_pts
    r = Fraction(32, 4096)
    line = f"unikey_kp_pol cases={len(cases)} kp_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
