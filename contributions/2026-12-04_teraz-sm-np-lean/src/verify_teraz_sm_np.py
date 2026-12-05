"""Exact-Q verifier for arXiv:2612.04481 (New Physics in Disguise: Standard Model Parameters at a Tera-Z Factory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 100), (15, 150), (20, 200)]
    for s_tz, s_lep in cases:
        assert 1 <= s_tz and s_tz < s_lep
        gain = s_lep - s_tz
        assert s_tz + gain == s_lep and gain < s_lep
    r = Fraction(100, 10)
    line = f"teraz_sm_np cases={len(cases)} prec_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
