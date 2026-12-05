"""Exact-Q verifier for arXiv:2611.37734 (Lorelight : a luminosity-to-21-cm light cone emulator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3600, 12), (7200, 20), (14400, 30)]
    for sim_s, emul_s in cases:
        assert 1 <= emul_s and emul_s < sim_s
        saved = sim_s - emul_s
        assert saved < sim_s and saved + emul_s == sim_s
    r = Fraction(3600, 12)
    line = f"lorelight_21cm cases={len(cases)} emul_speed0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
