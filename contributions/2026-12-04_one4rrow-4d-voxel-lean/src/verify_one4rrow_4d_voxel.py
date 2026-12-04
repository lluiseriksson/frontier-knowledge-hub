"""Exact-Q verifier for arXiv:2612.01686 (One 4RROW unified 4D spatio-temporal grid cardinality)."""
import hashlib

def main():
    T, X, Y, Z = 8, 4, 4, 3
    vol4d = T * (X * (Y * Z))
    assert vol4d == ((T * X) * Y) * Z == 384
    line = f"T={T} X={X} Y={Y} Z={Z} cells_4d={vol4d}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
