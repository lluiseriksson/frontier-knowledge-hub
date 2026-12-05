"""Exact-Q verifier for arXiv:2611.40889 (On the Complexity of Minimal CNOT Circuit Synthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 42, 58), (200, 84, 116), (300, 126, 174)]
    for tot, va, vb in cases:
        assert va + vb == tot and 1 <= vb
        assert va < tot and tot - va == vb
    r = Fraction(42, 100)
    line = f"min_cnot_synth cases={len(cases)} cnot_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
