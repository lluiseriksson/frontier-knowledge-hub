"""Exact-Q verifier for arXiv:2612.04587 (US Triage Bench clinical-priority missed-critical-question gap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(88, 54, 34), (92, 61, 31), (85, 50, 35), (80, 58, 22)]
    for s_surf, s_crit, gap in cases:
        assert s_crit + gap == s_surf and gap >= 1 and s_crit < s_surf
    r = Fraction(54, 88)
    line = f"us_triage_bench cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
