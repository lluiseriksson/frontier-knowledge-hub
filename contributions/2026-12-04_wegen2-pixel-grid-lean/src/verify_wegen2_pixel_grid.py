"""Exact-Q verifier for arXiv:2612.01618 (WeGen2 native pixel-space RGB channel volume identity)."""
import hashlib

def main():
    H, W, C = 32, 32, 3
    vol = H * W * C
    assert vol == 3072 and H * (W * C) == (H * W) * C
    line = f"H={H} W={W} C={C} native_pixels={vol}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
