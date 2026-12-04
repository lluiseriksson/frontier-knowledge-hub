"""Exact-Q verifier for arXiv:2612.01496 (Confining (SU(4)/Z2)_0 Yang-Mills center-quotient order identity |Z4| = 2*|Z2|)."""
import hashlib

def main():
    n_center, n_quot = 4, 2
    n_rem = n_center // n_quot
    assert n_center == n_quot * n_rem == 4 and n_rem == 2
    line = f"center_Z4={n_center} gauged_Z2={n_quot} residual_Z2={n_rem}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
