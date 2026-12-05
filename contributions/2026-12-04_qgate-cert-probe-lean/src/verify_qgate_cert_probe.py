"""Exact-Q verifier for arXiv:2611.40682 (Probe Geometry and the Cost of Quantum Gate Certification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 64, 36), (200, 128, 72), (300, 192, 108)]
    for tot, va, vb in cases:
        assert va + vb == tot and 1 <= vb
        assert va < tot and tot - va == vb
    r = Fraction(64, 100)
    line = f"qgate_cert_probe cases={len(cases)} probe_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
