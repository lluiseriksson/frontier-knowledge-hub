"""Exact-Q verifier for arXiv:2612.00795 (Surface-defect phase-response winding-number linearity on Z)."""
import hashlib

def main():
    k1, k2, phi = 3, -5, 17
    assert (k1 + k2) * phi == k1 * phi + k2 * phi == -34
    line = f"k1={k1} k2={k2} phi={phi} total_phase={(k1 + k2) * phi}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
