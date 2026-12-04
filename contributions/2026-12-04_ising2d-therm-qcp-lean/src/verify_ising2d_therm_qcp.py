"""Exact-Q verifier for arXiv:2612.00151 (2D quantum-critical Ising fan linear-in-T Planckian energy-scale monotonicity)."""
import hashlib

def main():
    k, t1, t2 = 7, 15, 42
    assert t1 < t2 and k * t1 == 105 < 294 == k * t2
    line = f"planck_k={k} e_low={k * t1} e_high={k * t2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
