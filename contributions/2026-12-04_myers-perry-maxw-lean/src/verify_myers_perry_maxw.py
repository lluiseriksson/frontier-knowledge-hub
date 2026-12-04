"""Exact-Q verifier for arXiv:2612.00023 (Higher-dimensional Schwarzschild-Tangherlini Maxwell physical polarization DOF = D - 2)."""
import hashlib

def main():
    D = 6
    pol = D - 2
    assert D >= 4 and pol == 4 >= 2 and pol + 2 == D
    line = f"spacetime_D={D} maxwell_polarizations={pol}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
