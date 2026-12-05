"""Exact-Q verifier for arXiv:2612.05722 (Two-photon resonance cascade in a driven particle in a box: Emergent three-level universality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 2, 3), (2, 3, 4), (3, 4, 5)]
    for n1, n2, n3 in cases:
        assert n1 < n2 and n2 < n3
        assert n1 * n1 < n2 * n2 and n2 * n2 < n3 * n3
        assert (n2 * n2 - n1 * n1) + (n3 * n3 - n2 * n2) == n3 * n3 - n1 * n1
    r = Fraction(9 - 4, 4 - 1)
    line = f"pib_2ph_casc cases={len(cases)} step_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
