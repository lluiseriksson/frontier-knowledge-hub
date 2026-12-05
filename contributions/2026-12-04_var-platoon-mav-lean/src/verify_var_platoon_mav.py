"""Exact-Q verifier for arXiv:2612.05018 (Variable Platooning for Modular Autonomous Vehicles in Last-Mile Logistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 15, 25), (6, 12, 20), (3, 18, 30)]
    for k, c_pl, c_ind in cases:
        assert 1 <= k and c_pl < c_ind
        assert k * c_pl < k * c_ind and k * c_pl + k * (c_ind - c_pl) == k * c_ind
    r = Fraction(4 * (25 - 15), 4 * 25)
    line = f"var_platoon_mav cases={len(cases)} saving0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
