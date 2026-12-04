"""Exact-Q verifier for arXiv:2612.01606 (E-NeuroNet depthwise-separable 3D neuroimage conv parameter savings)."""
import hashlib

def main():
    k3, cin, cout = 27, 16, 32
    p_std = k3 * cin * cout
    p_sep = k3 * cin + cin * cout
    assert p_sep == 944 < 13824 == p_std
    line = f"sep_3d_params={p_sep} std_3d_params={p_std}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
