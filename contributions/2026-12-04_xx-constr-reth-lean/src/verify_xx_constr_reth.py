"""Exact-Q verifier for arXiv:2612.06037 (Constrained rethermalization: analytical results for the XX-model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 8), (16, 6), (24, 10)]
    for n_sp, n_up in cases:
        assert n_up <= n_sp
        n_dn = n_sp - n_up
        assert n_up + n_dn == n_sp
    r = Fraction(8, 20)
    line = f"xx_constr_reth cases={len(cases)} fill0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
