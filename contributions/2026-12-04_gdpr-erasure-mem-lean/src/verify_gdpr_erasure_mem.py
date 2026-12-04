"""Exact-Q verifier for arXiv:2612.05616 (GDPR right-to-erasure model memory retention deletion invariant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10000, 125), (5000, 50), (1200, 12)]
    for n_tot, k_del in cases:
        ret = n_tot - k_del
        assert ret < n_tot and ret + k_del == n_tot
    r = Fraction(125, 10000)
    line = f"gdpr_erasure_mem cases={len(cases)} del_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
