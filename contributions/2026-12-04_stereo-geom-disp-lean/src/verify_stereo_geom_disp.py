"""Exact-Q verifier for arXiv:2612.01501 (Stereo Geometry Transformer inverse-depth disparity ordering)."""
import hashlib

def main():
    fB = 240
    d_far, d_near = 4, 12
    assert d_far < d_near and fB // d_near == 20 < 60 == fB // d_far
    line = f"fB={fB} z_near={fB // d_near} z_far={fB // d_far}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
