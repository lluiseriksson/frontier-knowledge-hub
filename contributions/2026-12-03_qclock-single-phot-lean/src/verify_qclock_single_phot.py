"""Exact-Q audit for arXiv:2612.01548 (Joscha Hanel, Zenghui Jiang, Jialiang Wang et al.):
Single Photons Carry the Clock: Deterministic Quantum Synchronization over an Intercity Fiber Link:
exact rational verification of bidirectional single-photon Einstein-Poincare clock-offset extraction:
if Alice sends at t_A and Bob receives at t_B = t_A + tau + delta, and Bob sends at t_B' and Alice
receives at t_A' = t_B' + tau - delta (symmetric fiber propagation time tau!), then:
- Round-trip delay tau == ((t_B - t_A) + (t_A' - t_B')) / 2 (INDEPENDENT of clock offset delta!),
- Clock offset delta == ((t_B - t_A) - (t_A' - t_B')) / 2 (INDEPENDENT of fiber length tau!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact bidirectional single-photon time-transfer cancellation over symmetric fiber link:
    for tau, delta, tA, tBp in (
        (Fraction(150), Fraction(23, 2), Fraction(1000), Fraction(1400)),
        (Fraction(275, 2), Fraction(-17, 4), Fraction(500), Fraction(900)),
        (Fraction(420), Fraction(0), Fraction(0), Fraction(1000)),
    ):
        tB = tA + tau + delta
        tAp = tBp + tau - delta
        d_ab = tB - tA
        d_ba = tAp - tBp
        tau_est = (d_ab + d_ba) / 2
        delta_est = (d_ab - d_ba) / 2
        assert tau_est == tau and delta_est == delta
    checks.append("qclock_single_phot:exact_offset_and_tau=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("QCLOCK_SINGLE_PHOT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
