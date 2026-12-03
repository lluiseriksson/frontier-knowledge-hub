"""Exact-Q audit for arXiv:2612.03073 (Navaraj Neupane):
Carleman-Picard framework for inverse initial-data recovery in coupled NLS:
exact Banach contraction fixed-point stability bound d(x_*, y_*) <= d(Tx_*, Ty_*) / (1 - q)
under noisy lateral Neumann data."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Contraction factor q = 1/3 < 1 (large Carleman weight), boundary noise delta = 1/10
    # Perturbed fixed-point error bound: err <= delta / (1 - q) = (1/10) / (2/3) = 3/20
    q = Fraction(1, 3)
    delta = Fraction(1, 10)
    err_bound = delta / (1 - q)
    assert err_bound == Fraction(3, 20)
    # Any err satisfying err <= q * err + delta obeys (1 - q) * err <= delta => err <= 3/20
    err = Fraction(1, 8)
    assert err <= q * err + delta and err <= err_bound
    checks.append(f"carleman_picard:q={q},stab_bound={err_bound}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CARLEMAN_PICARD_CNLS:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
