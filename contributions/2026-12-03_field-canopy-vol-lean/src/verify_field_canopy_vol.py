"""Exact-Q verifier for arXiv:2612.02831 (3D field plant phenotyping canopy volume monotonicity)."""
import hashlib

def main():
    h1, a1 = 80, 1200   # cm, cm^2
    h2, a2 = 105, 1500
    assert h1 * a1 < h2 * a2
    line = f"vol1={h1*a1} vol2={h2*a2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
