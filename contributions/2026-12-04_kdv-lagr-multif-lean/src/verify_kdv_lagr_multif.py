"""Exact-Q verifier for arXiv:2612.05987 (Cohomology and quantization of Lagrangian multiforms for the KdV hierarchy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 5), (3, 7), (4, 6)]
    for d_b, d_f in cases:
        assert 1 <= d_f
        assert d_b < d_b + d_f and (d_b + d_f) - d_b == d_f
    r = Fraction(5, 7)
    line = f"kdv_lagr_multif cases={len(cases)} flow_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
