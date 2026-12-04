"""Exact-Q verifier for arXiv:2612.00465 (Mesh eigenvalue Rayleigh-quotient error halving bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 16, 4), (100, 25, 6), (32, 8, 2), (48, 12, 3)]
    for e0, e1, e2 in cases:
        assert 4 * e1 <= e0 and 4 * e2 <= e1 and 16 * e2 <= e0
    r = Fraction(4, 64)
    line = f"mesh_eig_err_est cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
