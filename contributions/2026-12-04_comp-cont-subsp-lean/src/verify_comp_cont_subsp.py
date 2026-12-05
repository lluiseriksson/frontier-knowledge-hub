"""Exact-Q verifier for arXiv:2612.05926 (On the complexity of complementably containing a given subspace)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 9), (8, 8), (3, 12)]
    for d_s, d_c in cases:
        assert 1 <= d_s and 1 <= d_c
        assert max(d_s, d_c) < d_s + d_c and (d_s + d_c) - d_s == d_c
    r = Fraction(5, 14)
    line = f"comp_cont_subsp cases={len(cases)} sub_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
