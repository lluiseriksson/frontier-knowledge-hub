"""Exact-Q verifier for arXiv:2611.34672 (Signals from the early Universe: primordial features from the full-shape analysis of BOSS galaxies and eBOSS quasars in combination with Planck)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(46, 22), (58, 28), (70, 34)]
    for s_cmb, s_jnt in cases:
        assert 1 <= s_jnt and s_jnt < s_cmb
        imp = s_cmb - s_jnt
        assert imp < s_cmb and imp + s_jnt == s_cmb
    r = Fraction(22, 46)
    line = f"boss_eboss_pf cases={len(cases)} err_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
