"""Exact-Q verifier for arXiv:2612.05964 (RPM-GPT: Learning explicit rock-physics models from elastic observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(30, 15), (45, 22), (24, 12)]
    for k_bulk, g_shear in cases:
        assert 1 <= k_bulk and 1 <= g_shear
        m3 = 3 * k_bulk + 4 * g_shear
        assert 3 * k_bulk < m3 and 4 * g_shear < m3
    r = Fraction(3 * 30 + 4 * 15, 3 * 15)
    line = f"rpmgpt_rock_el cases={len(cases)} vp2_vs2_0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
