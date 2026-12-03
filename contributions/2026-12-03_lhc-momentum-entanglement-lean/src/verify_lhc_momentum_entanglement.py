"""Exact-Q audit for arXiv:2612.03829 (Fabbrichesi, Floreanini, Marzola):
LHC particle-momentum Bell-state & Bell-mixture entanglement (concurrence & CHSH)."""
from fractions import Fraction
import hashlib

def bell_mixture_metrics(p: Fraction):
    # Mixture rho = p |Phi+><Phi+| + (1-p) |Psi+><Psi+|
    # Reduced 1-qubit state is always I/2 -> purity = 1/2
    # Exact concurrence C(rho) = |2p - 1|
    # Exact Bell-CHSH witness (with rational approx 7/5 < sqrt(2)): S_rat = |2p - 1| * 14/5
    # Exact squared Tsirelson CHSH: S_max^2 = 8 * (2p - 1)^2
    conc = abs(2 * p - 1)
    conc_sq = (2 * p - 1) ** 2
    assert conc_sq == 1 - 4 * p * (1 - p)
    s_max_sq = 8 * conc_sq
    s_rat = conc * Fraction(14, 5)
    return conc, s_max_sq, s_rat

def main():
    checks = []
    # H -> ZZ* / gluon fusion t-tbar: pure Bell state (p = 1)
    c1, ssq1, sr1 = bell_mixture_metrics(Fraction(1, 1))
    assert c1 == 1 and ssq1 == 8 and sr1 == Fraction(14, 5) > 2
    checks.append(f"pure_bell:C={c1},S2={ssq1},Srat={sr1}")

    # q qbar -> t tbar Bell mixture (p = 9/10): strong entanglement, CHSH violated
    c2, ssq2, sr2 = bell_mixture_metrics(Fraction(9, 10))
    assert c2 == Fraction(4, 5) and ssq2 == Fraction(128, 25) > 4 and sr2 == Fraction(56, 25) > 2
    checks.append(f"qqbar_mix_9_10:C={c2},S2={ssq2},Srat={sr2}")

    # Equal Bell mixture (p = 1/2): separable, C = 0
    c3, ssq3, sr3 = bell_mixture_metrics(Fraction(1, 2))
    assert c3 == 0 and ssq3 == 0 and sr3 == 0
    checks.append(f"equal_mix_1_2:C={c3},S2={ssq3},Srat={sr3}")

    # Threshold check: 8*(2p-1)^2 > 4 iff (2p-1)^2 > 1/2; at p=6/7, (2p-1)^2 = 25/49 > 1/2
    c4, ssq4, sr4 = bell_mixture_metrics(Fraction(6, 7))
    assert c4 == Fraction(5, 7) and ssq4 == Fraction(200, 49) > 4 and sr4 == 2
    checks.append(f"threshold_6_7:C={c4},S2={ssq4},Srat={sr4}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LHC_MOMENTUM_ENTANGLEMENT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
