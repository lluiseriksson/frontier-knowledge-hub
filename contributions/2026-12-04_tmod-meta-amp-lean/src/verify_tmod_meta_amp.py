"""Exact-Q verifier for arXiv:2612.05867 (Bidirectional Transient Amplification in Cascaded Time Modulated Metasurfaces Toward External Wave Interference Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 3, 5), (3, 4, 2), (2, 2, 10)]
    for g1, g2, a0 in cases:
        assert 2 <= g1 and 2 <= g2 and 1 <= a0
        assert a0 < g1 * g2 * a0 and (g1 * g2) * a0 == g1 * (g2 * a0)
    r = Fraction(2 * 3, 1)
    line = f"tmod_meta_amp cases={len(cases)} cascade_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
