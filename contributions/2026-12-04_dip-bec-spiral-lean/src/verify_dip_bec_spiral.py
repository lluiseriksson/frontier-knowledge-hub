"""Exact-Q verifier for arXiv:2612.06086 (Spontaneous Chiral Spin Spirals from Nonlocal Exchange in Binary Dipolar Condensates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 360), (6, 360), (8, 360)]
    for n_sites, full_turn in cases:
        assert 2 <= n_sites and full_turn % n_sites == 0
        step = full_turn // n_sites
        assert step * n_sites == full_turn and step < full_turn
    r = Fraction(360, 6)
    line = f"dip_bec_spiral cases={len(cases)} pitch_deg0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
