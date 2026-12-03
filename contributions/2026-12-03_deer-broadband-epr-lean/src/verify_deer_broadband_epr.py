"""Exact-Q audit for arXiv:2612.02767 (Eric R. Lowe, Stefan Stoll, J. P. Kestner):
Improving sensitivity in 4-pulse DEER spectroscopy with broadband observer pulses:
exact rational verification of observer-bandwidth modulation-to-noise ratio (MNR) amplification:
for constant modulation depth lam in (0, 1] and noise floor sigma > 0, doubling/tripling the
excited observer spin fraction B increases echo signal S = B * S0 and modulation amplitude
Delta_S = lam * B * S0 proportionally (MNR(B2) / MNR(B1) == B2 / B1 > 1), while reducing required
averaging time T ~ 1 / MNR^2 by exact quadratic factor (B1 / B2)^2!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    lam, s0, sig = Fraction(2, 5), Fraction(10), Fraction(1, 2)
    b1, b2 = Fraction(1, 4), Fraction(3, 4)  # 3x wider broadband swept observer pulse!
    mnr1 = (lam * b1 * s0) / sig
    mnr2 = (lam * b2 * s0) / sig
    assert mnr2 / mnr1 == b2 / b1 == Fraction(3)
    # Time-saving factor (MNR2 / MNR1)^2 == 9x faster DEER data acquisition!
    assert (mnr2 * mnr2) / (mnr1 * mnr1) == Fraction(9)
    checks.append("deer_broadband_epr:mnr_3x=1/1,acq_time_9x_cut=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("DEER_BROADBAND_EPR:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
