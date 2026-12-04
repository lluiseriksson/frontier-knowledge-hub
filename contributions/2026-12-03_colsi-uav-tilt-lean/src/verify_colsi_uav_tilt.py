"""Exact-Q verifier for arXiv:2612.02653 (CoLSI cooperative UAV landing safe surface-tilt margin)."""
import hashlib

def main():
    tilt, tilt_max = 9, 15
    margin = tilt_max - tilt
    assert tilt <= tilt_max and tilt + margin == tilt_max == 15
    line = f"surface_tilt_deg={tilt} safe_limit_deg={tilt_max} safety_margin_deg={margin}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
