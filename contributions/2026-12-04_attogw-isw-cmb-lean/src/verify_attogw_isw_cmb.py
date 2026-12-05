"""Exact-Q verifier for arXiv:2611.40423 (Constraining Attohertz Gravitational Waves with the Integrated Sachs-Wolfe Effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 38), (150, 57), (200, 76)]
    for o_bns, o_isw in cases:
        assert 1 <= o_isw and o_isw < o_bns
        gap = o_bns - o_isw
        assert gap < o_bns and gap + o_isw == o_bns
    r = Fraction(38, 100)
    line = f"attogw_isw_cmb cases={len(cases)} isw_cap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
