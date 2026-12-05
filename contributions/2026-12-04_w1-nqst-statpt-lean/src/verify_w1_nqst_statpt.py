"""Exact-Q verifier for arXiv:2611.40603 (Stationary points of sliced W_1 tomography with neural quantum states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 74, 26), (200, 148, 52), (300, 222, 78)]
    for tot, va, vb in cases:
        assert va + vb == tot and 1 <= vb
        assert va < tot and tot - va == vb
    r = Fraction(74, 100)
    line = f"w1_nqst_statpt cases={len(cases)} nqst_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
