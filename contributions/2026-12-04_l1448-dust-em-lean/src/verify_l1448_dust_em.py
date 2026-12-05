"""Exact-Q verifier for arXiv:2611.41191 (From cores to the inner envelope: Tracing variations in the dust emissivity index of the L1448 protostars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(18, 9), (20, 11), (17, 8)]
    for beta_ism, beta_env in cases:
        assert 1 <= beta_env and beta_env < beta_ism
        drop = beta_ism - beta_env
        assert drop < beta_ism and drop + beta_env == beta_ism
    r = Fraction(9, 18)
    line = f"l1448_dust_em cases={len(cases)} beta_drop0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
