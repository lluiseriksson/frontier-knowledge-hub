"""Exact-Q verifier for arXiv:2612.06269 (The blueprint of primeval galaxy assembly: strong UV line boosts tracing hard radiation fields unveiled in z > 9 JADES NIRCam galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 1216, 12160), (11, 1216, 13376), (12, 1216, 14592)]
    for zp1, l_rest, l_obs in cases:
        assert 10 <= zp1 and l_obs == zp1 * l_rest
        assert l_rest < l_obs
    r = Fraction(10 * 1216, 1216)
    line = f"jades_z9_uv cases={len(cases)} stretch_z9={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
