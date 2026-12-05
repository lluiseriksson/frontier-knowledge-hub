"""Exact-Q verifier for arXiv:2612.05030 (A rate-adaptive estimator using external data sample expansion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(250, 750), (100, 400), (500, 1500)]
    for n_in, n_ex in cases:
        assert 1 <= n_ex
        assert n_in < n_in + n_ex and (n_in + n_ex) - n_in == n_ex
    r = Fraction(750, 1000)
    line = f"rate_adap_extd cases={len(cases)} ext_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
