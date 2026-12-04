"""Exact-Q verifier for arXiv:2612.02305 (TauFOS 2-meter telescope quadratic aperture collecting-area scaling)."""
import hashlib

def main():
    d1, d2 = 100, 200
    assert d1 * d1 == 10000 < 40000 == d2 * d2 and d2 * d2 == 4 * (d1 * d1)
    line = f"d1_cm={d1} d2_cm={d2} area_ratio={(d2 * d2) // (d1 * d1)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
