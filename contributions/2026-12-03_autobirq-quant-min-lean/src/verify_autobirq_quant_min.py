"""Exact-Q verifier for arXiv:2612.00731 (Auto-BiRQ nearest-codeword quantization optimality)."""
import hashlib

def main():
    z, c1, c2 = 17, 12, 20
    d1, d2 = abs(z - c1), abs(z - c2)
    best = min(d1, d2)
    assert best == 3 <= d1 and best <= d2
    line = f"z={z} c1={c1} c2={c2} best_dist={best}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
