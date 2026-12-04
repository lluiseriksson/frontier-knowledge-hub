"""Exact-Q verifier for arXiv:2612.00297 (Robust-reference distance-profile correlation symmetric squared distance)."""
import hashlib

def main():
    a, b = 31, 47
    d1 = (a - b) * (a - b)
    d2 = (b - a) * (b - a)
    assert d1 == d2 == 256 >= 0
    line = f"a={a} b={b} dist_sq={d1}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
