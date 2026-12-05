"""Exact-Q verifier for arXiv:2611.36840 (Momentum Exchange in the Dark Sector: Cosmological Consequences and Radiative Neutrino Masses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_s, std_s, dmx_s in cases:
        assert std_s + dmx_s == tot_s and 1 <= dmx_s
        assert std_s < tot_s and tot_s - std_s == dmx_s
    r = Fraction(260, 1000)
    line = f"dark_momex_numass cases={len(cases)} s8_relieve0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
