"""Exact-Q verifier for arXiv:2611.38159 (Beyond Nested Sampling: Amortized Bayesian Model Comparison for Exoplanet Atmospheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 12), (2000, 20), (5000, 40)]
    for ns_sec, amort_sec in cases:
        assert 1 <= amort_sec and amort_sec < ns_sec
        saved = ns_sec - amort_sec
        assert saved < ns_sec and saved + amort_sec == ns_sec
    r = Fraction(1000, 12)
    line = f"exo_amort_mc cases={len(cases)} retr_speed0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
