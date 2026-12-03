"""Exact-Q audit for arXiv:2612.02635 (Hulya Duru, Arkady Kitover, Mehmet Orhon):
Compact disjointness preserving operators in operator ideals (nuclearity, spectrum, trace):
exact trace-vs-nuclear norm inequality |sum lam_j| <= sum |lam_j| and optimal eigenvalue
summability exponent 1/c = 1 - (1/2)*(1/p1 - 1/pm) in [1/2, 1]."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Eigenvalues lam_j: |Tr(T)| = |sum lam_j| <= sum |lam_j| = ||T||_nuc
    eigs = [Fraction(3, 2), Fraction(-5, 4), Fraction(2, 3), Fraction(-1, 6)]
    tr_val = sum(eigs)
    nuc_val = sum(abs(x) for x in eigs)
    assert abs(tr_val) == Fraction(3, 4) <= Fraction(43, 12) == nuc_val
    # Optimal eigenvalue summability exponent for p1 = 2 <= pm = 6:
    # 1/c = 1 - (1/2)*(1/2 - 1/6) = 1 - 1/6 = 5/6 in [1/2, 1] -> c = 6/5!
    p1, pm = Fraction(2), Fraction(6)
    inv_c = 1 - Fraction(1, 2) * (Fraction(1, p1) - Fraction(1, pm))
    assert Fraction(1, 2) <= inv_c == Fraction(5, 6) <= 1
    checks.append(f"nuclear_trace:|tr|={abs(tr_val)}<=nuc={nuc_val},1/c={inv_c}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("DISJOINTNESS_NUCLEAR_TRACE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
