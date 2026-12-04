"""Exact-Q verifier for arXiv:2612.01157 (CMB spherical neural network harmonic multipole mode count (L+1)^2)."""
import hashlib

def main():
    L = 15
    modes = sum(2 * l + 1 for l in range(L + 1))
    assert modes == (L + 1) ** 2 == 256
    line = f"l_max={L} total_alm_modes={modes}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
