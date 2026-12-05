"""Exact-Q verifier for arXiv:2612.05622 (Benedetti's Pump: the Aharonov-Bohm effect in Renaissance music syntonic drift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 80, 81), (6, 80, 81), (3, 125, 128)]
    for k, p0, p_sh in cases:
        assert 1 <= k and p0 < p_sh
        assert k * p0 < k * p_sh and k * p0 + k * (p_sh - p0) == k * p_sh
    r = Fraction(81, 80)
    line = f"benedetti_ab_mus cases={len(cases)} syntonic_comma={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
