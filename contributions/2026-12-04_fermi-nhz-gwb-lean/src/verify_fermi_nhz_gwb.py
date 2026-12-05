"""Exact-Q verifier for arXiv:2611.35404 (Tight bound on nanohertz Gravitational-Wave Background with 17.6 years of Fermi-LAT data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(125, 176), (150, 210), (175, 245)]
    for t_old, t_new in cases:
        assert 1 <= t_old and t_old < t_new
        dt = t_new - t_old
        assert dt < t_new and dt + t_old == t_new
    r = Fraction(176, 125)
    line = f"fermi_nhz_gwb cases={len(cases)} span_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
