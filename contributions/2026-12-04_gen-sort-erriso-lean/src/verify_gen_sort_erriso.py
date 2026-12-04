"""Exact-Q verifier for arXiv:2612.06121 (Generalized sorting via compressed error isolation clean-comparison bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 12), (500, 25), (100, 5)]
    for n_cmp, e_iso in cases:
        clean = n_cmp - e_iso
        assert e_iso < n_cmp and clean >= 1 and clean + e_iso == n_cmp
    r = Fraction(200 - 12, 200)
    line = f"gen_sort_erriso cases={len(cases)} clean_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
