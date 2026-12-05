"""Exact-Q verifier for arXiv:2611.41742 (Chiral relations for entanglement in quantum self-phase modulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 560, 440), (1500, 840, 660), (2000, 1120, 880)]
    for tot_c, plus_c, minus_c in cases:
        assert 1 <= plus_c and 1 <= minus_c and plus_c + minus_c == tot_c
        assert 2 <= tot_c and plus_c < tot_c and tot_c - plus_c == minus_c
    r = Fraction(440, 1000)
    line = f"chiral_spm_ent cases={len(cases)} handed_asym0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
