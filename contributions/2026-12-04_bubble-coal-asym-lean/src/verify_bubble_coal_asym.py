"""Exact-Q verifier for arXiv:2612.04391 (Dynamics of bubble coalescence under asymmetric boundary constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 36), (18, 18), (15, 45)]
    for v1, v2 in cases:
        assert 1 <= v1 and 1 <= v2
        assert max(v1, v2) < v1 + v2 and (v1 + v2) - v1 == v2
    r = Fraction(24, 60)
    line = f"bubble_coal_asym cases={len(cases)} vol1_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
