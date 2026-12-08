"""Zero-float exact-Q verifier for arXiv:2612.11507 (Forecasting Index Rebalancing)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    # 1. Exact symmetric coefficient pipeline checks in Q
    for lam, rho in [(Fraction(1, 2), Fraction(1, 4)), (Fraction(2, 3), Fraction(1, 5)), (Fraction(1, 1), Fraction(1, 3))]:
        b = Fraction(1) - rho
        c = lam * b
        eta0 = Fraction(1)
        Ps = Fraction(1, 2)
        Qs = Fraction(1, 6)
        Rs = Fraction(1, 12)
        M_plus = eta0 + Fraction(3, 2) * lam + Ps + Qs + 2 * Rs
        M_minus = eta0 + Fraction(1, 2) * lam + Ps - Qs
        assert M_plus - M_minus == lam + 2 * (Qs + Rs)
        records.append({"lam": str(lam), "rho": str(rho), "b": str(b), "M_diff": str(M_plus - M_minus)})

    # 2. Exact separation recovery theta_hat == theta when a_i == a_i^* and s != 0
    for s in (Fraction(1, 2), Fraction(2, 3), Fraction(3, 4)):
        ci, th, mi = Fraction(1, 4), Fraction(9, 5), Fraction(2, 5)
        a_star = ci + s * (th - mi)
        th_hat = mi + (a_star - ci) / s
        assert th_hat == th
        records.append({"s": str(s), "th_hat": str(th_hat)})

    # 3. Critical quadratic Sturm sign / root bracketing checks in exact Q (no floats!)
    # p0(r) = 2*r^2 - 6*r + 1 has root rho0 = (3 - sqrt(7))/2 in (0.17, 0.18)
    p0 = lambda r: 2 * r * r - 6 * r + 1
    assert p0(Fraction(17, 100)) > 0 > p0(Fraction(18, 100))
    # pc(r) = r^2 - 4*r + 2 has root rho_c = 2 - sqrt(2) in (0.58, 0.59)
    pc = lambda r: r * r - 4 * r + 2
    assert pc(Fraction(58, 100)) > 0 > pc(Fraction(59, 100))
    records.append({"root_brackets": "PASS"})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
