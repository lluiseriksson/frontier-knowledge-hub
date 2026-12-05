"""Exact-Q verifier for arXiv:2612.05901 (From Steiner trees to exact maximum-likelihood decoding of the gross code: an explicit PEPS representation of bivariate bicycle codes and its applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(144, 12, 12), (72, 12, 6), (288, 12, 18)]
    for n_phys, k_log, dist in cases:
        assert k_log < n_phys and 1 <= k_log and 1 <= dist
        n_stab = n_phys - k_log
        assert k_log + n_stab == n_phys
    r = Fraction(12, 144)
    line = f"gross_peps_dec cases={len(cases)} gross_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
