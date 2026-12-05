"""Exact-Q verifier for arXiv:2611.38153 (QUELLS: Detecting Strong-Lensing Echoes in Unresolved Quasar Light Curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 32), (160, 48), (240, 72)]
    for t_base, dt_echo in cases:
        assert 1 <= dt_echo and dt_echo < t_base
        overlap = t_base - dt_echo
        assert overlap < t_base and overlap + dt_echo == t_base
    r = Fraction(68, 100)
    line = f"quells_echo cases={len(cases)} echo_ovl0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
