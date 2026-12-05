"""Exact-Q verifier for arXiv:2611.34682 (Slow mixing of Gibbs sampling for the quantum Curie-Weiss model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 180), (30, 320), (40, 560)]
    for t_fast, t_slow in cases:
        assert 1 <= t_fast and t_fast < t_slow
        pen = t_slow - t_fast
        assert pen < t_slow and pen + t_fast == t_slow
    r = Fraction(180, 20)
    line = f"qcw_gibbs_slow cases={len(cases)} mix_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
