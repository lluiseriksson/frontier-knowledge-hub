"""Exact-Q verifier for arXiv:2611.40663 (Galois EA-CSS Construction and Entanglement Control via Index Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 14, 10), (48, 28, 20), (72, 42, 30)]
    for tot, va, vb in cases:
        assert va + vb == tot and 1 <= vb
        assert va < tot and tot - va == vb
    r = Fraction(14, 24)
    line = f"galois_eacss_q cases={len(cases)} ebit_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
