"""Exact-Q verifier for arXiv:2612.01190 (ARLIFT training-free resolution extrapolation area scaling)."""
import hashlib

def main():
    H, W, s = 32, 48, 2
    assert (s * H) * (s * W) == (s * s) * (H * W) == 6144
    line = f"base_area={H * W} extrap_scale={s} extrap_area={(s * H) * (s * W)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
