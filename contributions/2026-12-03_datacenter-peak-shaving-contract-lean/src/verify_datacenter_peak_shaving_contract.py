"""Exact-Q verifier for AI data-center quadratic energy peak-shaving & delay-discount joint surplus (arXiv:2612.02729)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Quadratic energy cost C(L1, L2) = c * (L1^2 + L2^2) for 2-slot workload L1 + L2 = W:
    # Shifting s units of delay-tolerant workload from peak L1 to off-peak L2 reduces cost by:
    # C(L1, L2) - C(L1 - s, L2 + s) = 2 * c * s * (L1 - L2 - s)!
    # Maximum peak-shaving at s* = (L1 - L2) / 2 saves exactly c * (L1 - L2)^2 / 2!
    c = Fraction(1, 2)
    L1, L2 = Fraction(10), Fraction(4)  # Peak 10, off-peak 4, total W = 14
    s_opt = (L1 - L2) / 2  # shift 3 units -> balanced (7, 7)
    cost_base = c * (L1 * L1 + L2 * L2)  # 1/2 * 116 = 58
    cost_bal = c * ((L1 - s_opt) ** 2 + (L2 + s_opt) ** 2)  # 1/2 * 98 = 49
    savings = cost_base - cost_bal  # exact 9 = (1/2) * 36 / 2!
    sav_ok = (savings == c * ((L1 - L2) ** 2) / 2 == Fraction(9))

    # 2. Joint delay-discount contract feasibility:
    # User delay disutility = d * s (d = 1 -> disutility = 3); Data center offers discount D = 6 in (3, 9):
    # User net gain = 6 - 3 = +3 > 0 (IC/IR satisfied); Data center net gain = 9 - 6 = +3 > 0 (Win-Win)!
    d_user, discount = Fraction(3), Fraction(6)
    win_ok = (d_user < discount < savings and (discount - d_user) + (savings - discount) == savings - d_user == Fraction(6))
    ok &= (sav_ok and win_ok)
    lines.append(f"datacenter_peak_shaving: base={cost_base} bal={cost_bal} savings={savings} win_win_surplus={savings-d_user} ok={sav_ok and win_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
