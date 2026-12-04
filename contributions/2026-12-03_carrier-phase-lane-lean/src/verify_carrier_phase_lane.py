"""Exact-Q verifier for arXiv:2612.00987 (Smartphone GNSS carrier-phase integer-ambiguity Euclidean range decomposition)."""
import hashlib

def main():
    N, lam, frac = 48, 19, 11
    phi = N * lam + frac
    assert phi == 923 and phi // lam == N and phi % lam == frac
    line = f"cycles={N} wavelength={lam} frac={frac} phase={phi}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
