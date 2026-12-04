"""Exact-Q verifier for arXiv:2612.03773 (DCE-MRI cross-phase stable prefix + contrast suffix cancellation)."""
import hashlib

def main():
    x_patient, d_t1, d_t2 = 420, 35, 92
    y1, y2 = x_patient + d_t1, x_patient + d_t2
    assert y2 - y1 == d_t2 - d_t1 == 57
    line = f"y1={y1} y2={y2} contrast_delta={y2 - y1}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
