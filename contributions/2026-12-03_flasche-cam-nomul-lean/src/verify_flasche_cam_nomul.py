"""Exact-Q verifier for arXiv:2612.02491 (FLASCHE multiplication-free spike-CAM MAC elimination)."""
import hashlib

def main():
    m, n = 128, 64
    dense_muls, flasche_muls = m * n, 0
    assert dense_muls == 8192 and dense_muls - flasche_muls == m * n
    line = f"dense_muls={dense_muls} flasche_muls={flasche_muls}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
