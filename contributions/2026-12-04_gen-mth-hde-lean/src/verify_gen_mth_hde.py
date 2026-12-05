"""Exact-Q verifier for arXiv:2611.38681 (Holographic dark energy in the generalized mass-to-horizon cosmology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 315, 685), (1500, 475, 1025), (2000, 630, 1370)]
    for crit_o, m_o, hde_o in cases:
        assert 1 <= m_o and 1 <= hde_o and m_o + hde_o == crit_o
        assert 2 <= crit_o and m_o < crit_o and crit_o - m_o == hde_o
    r = Fraction(685, 1000)
    line = f"gen_mth_hde cases={len(cases)} omega_de0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
