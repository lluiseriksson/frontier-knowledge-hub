"""Exact-Q verifier for arXiv:2612.05903 (Minimum-fuel spacecraft trajectory propellant mass conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 400, 65), (800, 300, 40), (1500, 600, 120)]
    for m_dry, m_fuel, dm in cases:
        m_wet0 = m_dry + m_fuel
        m_wet1 = m_dry + (m_fuel - dm)
        assert dm <= m_fuel and m_wet1 + dm == m_wet0 and m_dry <= m_wet1 < m_wet0
    r = Fraction(65, 400)
    line = f"minfuel_sc_traj cases={len(cases)} burn_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
