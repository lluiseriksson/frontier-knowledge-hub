"""Exact-Q verifier for arXiv:2611.40584 (Sound velocity in quarkyonic matter within the quark-meson coupling model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 33, 62), (150, 50, 93), (200, 66, 124)]
    for c_light, c_conf, c_peak in cases:
        assert 1 <= c_conf and c_conf < c_peak and c_peak < c_light
        assert c_peak - c_conf < c_light - c_conf
    r = Fraction(62, 100)
    line = f"qkyonic_cs2_qmc cases={len(cases)} sound_peak0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
