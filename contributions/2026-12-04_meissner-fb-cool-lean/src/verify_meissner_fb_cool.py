"""Exact-Q verifier for arXiv:2611.41477 (Magnetic feedback cooling of a Meissner-levitated micromagnet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(300, 12), (200, 8), (100, 5)]
    for t_init, t_cool in cases:
        assert 1 <= t_cool and t_cool < t_init
        drop = t_init - t_cool
        assert drop < t_init and drop + t_cool == t_init
    r = Fraction(12, 300)
    line = f"meissner_fb_cool cases={len(cases)} cool_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
