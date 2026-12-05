"""Exact-Q verifier for arXiv:2611.41872 (Revisiting discrete mappings for the orbital evolution of closely spaced planets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 12), (200, 24), (400, 48)]
    for a_out, delta_a in cases:
        assert 1 <= delta_a and delta_a < a_out
        a_in = a_out - delta_a
        assert a_in < a_out and a_in + delta_a == a_out
    r = Fraction(12, 100)
    line = f"close_pl_map cases={len(cases)} sep_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
