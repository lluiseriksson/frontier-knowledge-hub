"""Exact-Q audit for arXiv:2612.03799 (Atta ur Rahman et al.):
Quantum camera boundary detector reference-state retention lower bound on purity
(hence nonperturbative upper bound on Renyi-2 entanglement)."""
from fractions import Fraction
import hashlib

def qubit_retention_check(p0: Fraction, c: Fraction):
    # rho_D = [[p0, c], [c, 1-p0]], Tr(rho_D^2) = p0^2 + (1-p0)^2 + 2*c^2
    purity = p0**2 + (1 - p0)**2 + 2 * c**2
    lb_tight = p0**2 + (1 - p0)**2
    lb_simple = p0**2
    lin_ent = 1 - purity
    lin_ub = 2 * p0 * (1 - p0)
    assert purity >= lb_tight >= lb_simple
    assert lin_ent <= lin_ub
    assert 1 - lb_tight == lin_ub
    return purity, lb_tight, lin_ent, lin_ub

def d3_retention_check(p0: Fraction, p1: Fraction, p2: Fraction):
    assert p0 + p1 + p2 == 1
    purity_diag = p0**2 + p1**2 + p2**2
    lb = p0**2 + (1 - p0)**2 / 2
    assert purity_diag - lb == (p1 - p2)**2 / 2 >= 0
    return purity_diag, lb

def main():
    checks = []
    # ETH-like regime (p0 = 1/2, c = 0): maximal entanglement, purity = 1/2
    pu1, lb1, le1, lub1 = qubit_retention_check(Fraction(1, 2), Fraction(0))
    assert pu1 == Fraction(1, 2) and le1 == Fraction(1, 2)
    checks.append(f"ETH:pur={pu1},lin={le1}")

    # Prethermal regime (p0 = 4/5, c = 1/10): purity = 17/25 + 1/50 = 7/10 >= 17/25
    pu2, lb2, le2, lub2 = qubit_retention_check(Fraction(4, 5), Fraction(1, 10))
    assert pu2 == Fraction(7, 10) and lb2 == Fraction(17, 25) and le2 == Fraction(3, 10) <= lub2
    checks.append(f"Prethermal:pur={pu2},lb={lb2},lin_ub={lub2}")

    # MBL-like regime (p0 = 19/20, c = 0): high retention -> tiny entanglement <= 19/200
    pu3, lb3, le3, lub3 = qubit_retention_check(Fraction(19, 20), Fraction(0))
    assert pu3 == Fraction(181, 200) and lub3 == Fraction(19, 200)
    checks.append(f"MBL:pur={pu3},lin_ub={lub3}")

    # 3-level boundary detector Cauchy-Schwarz bound
    pd, lb3d = d3_retention_check(Fraction(7, 10), Fraction(1, 5), Fraction(1, 10))
    assert pd == Fraction(27, 50) and lb3d == Fraction(107, 200)
    checks.append(f"d3_detector:pur={pd},lb={lb3d}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("QUANTUM_CAMERA_RETENTION:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
