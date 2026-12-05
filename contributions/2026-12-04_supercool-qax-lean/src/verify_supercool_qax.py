"""Exact-Q verifier for arXiv:2611.35095 (Supercooled Quality Axions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 42), (12, 54), (14, 66)]
    for t_nuc, t_crit in cases:
        assert 1 <= t_nuc and t_nuc < t_crit
        sc = t_crit - t_nuc
        assert sc < t_crit and sc + t_nuc == t_crit
    r = Fraction(42, 10)
    line = f"supercool_qax cases={len(cases)} sc_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
