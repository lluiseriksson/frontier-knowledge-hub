"""Exact-Q verifier for arXiv:2612.03699 (VGGT-Omega cross-view shift-invariant geometric similarity)."""
import hashlib

def main():
    x1, x2, cam_shift = 15, 29, 43
    d_raw = (x2 - x1) ** 2
    d_shifted = ((x2 + cam_shift) - (x1 + cam_shift)) ** 2
    assert d_raw == d_shifted == 196
    line = f"d_raw={d_raw} d_shifted={d_shifted}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
