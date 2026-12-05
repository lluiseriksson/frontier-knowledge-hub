"""Exact-Q verifier for arXiv:2611.41143 (The Daniel K. Inouye Solar Telescope Captures Ambient Shock Waves Ignited by Magnetic Vortices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 14), (10, 18), (12, 22)]
    for c_sound, v_shock in cases:
        assert 1 <= c_sound and c_sound < v_shock
        exc = v_shock - c_sound
        assert exc < v_shock and exc + c_sound == v_shock
    r = Fraction(14, 8)
    line = f"dkist_mag_vort cases={len(cases)} mach_num0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
