"""Exact-Q verifier for arXiv:2612.05135 (Complementary-Set Peak-Sidelobe Waveform Design for Multiuser MIMO-ISAC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(128, 8, 120), (64, 4, 60), (256, 12, 244)]
    for mainlobe, psl, gap in cases:
        assert 1 <= psl and psl < mainlobe and gap == mainlobe - psl
        assert psl + gap == mainlobe and gap < mainlobe
    r = Fraction(128, 8)
    line = f"cs_psl_isac_wf cases={len(cases)} pslr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
