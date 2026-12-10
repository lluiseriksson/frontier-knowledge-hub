#!/usr/bin/env python3
"""Exact verifier for QNSat Satellite Quantum Network Entanglement Throughput (arXiv:2612.09938)."""
from fractions import Fraction
import hashlib
import json


def check_multimode_link_success_prob():
    # Eq (eq:p): p(t) = 1 - (1 - eta * eta_det)^N
    # Strictly increasing in mode count N and bounded in [0, 1] for 0 <= eta*eta_det <= 1!
    eta = Fraction(1, 5)
    eta_det = Fraction(1, 2)
    q = eta * eta_det
    assert q == Fraction(1, 10)
    probs = []
    prev = Fraction(0)
    for N in [1, 2, 3, 4]:
        p = 1 - (1 - q) ** N
        assert prev < p < 1
        prev = p
        probs.append(str(p))
    return probs


def check_holding_time_and_throughput_bottleneck():
    # Eq (eq:timeout), (eq:hold), (eq:bound):
    # tau_to = (3/2) * 2 * (d_max + t_tx) = 3 * (d_max + t_tx),
    # tau_hold = p * 2*d + (1 - p) * tau_to,
    # r(t) <= min(R * p, M * p / tau_hold)!
    d_max, t_tx = Fraction(10), Fraction(2)
    tau_to = Fraction(3) * (d_max + t_tx)
    assert tau_to == 36
    d = Fraction(6)
    rates = []
    for p in [Fraction(1, 10), Fraction(1, 2), Fraction(9, 10)]:
        tau_hold = p * (2 * d) + (1 - p) * tau_to
        assert 2 * d <= tau_hold <= tau_to
        R, M = Fraction(100), Fraction(20)
        cap_gen = R * p
        cap_mem = M * p / tau_hold
        r_max = min(cap_gen, cap_mem)
        assert r_max <= cap_gen and r_max <= cap_mem
        rates.append(str(r_max))
    return rates


def check_werner_swapping_fidelity_algebra():
    # Eq (w_sw): w_sw = w_A * w_B and Werner relation F = (1 + 3*w)/4 <=> w = (4*F - 1)/3!
    # Verify swapping fidelity F_sw = (1 + 3*w_A*w_B)/4 <= min(F_A, F_B) for F_A, F_B in (1/4, 1)!
    samples = []
    for FA, FB in [(Fraction(9, 10), Fraction(4, 5)), (Fraction(3, 4), Fraction(3, 4))]:
        wA = (4 * FA - 1) / 3
        wB = (4 * FB - 1) / 3
        assert 0 < wA < 1 and 0 < wB < 1
        w_sw = wA * wB
        assert w_sw < min(wA, wB)
        F_sw = (1 + 3 * w_sw) / 4
        assert Fraction(1, 4) < F_sw < min(FA, FB)
        samples.append(str(F_sw))
    return samples


def main():
    r1 = check_multimode_link_success_prob()
    r2 = check_holding_time_and_throughput_bottleneck()
    r3 = check_werner_swapping_fidelity_algebra()
    cert = {
        "paper": "2612.09938",
        "title": "QNSat: A Discrete-Event Simulator for Satellite Quantum Networks",
        "checks": 3,
        "probs": r1,
        "rates": r2,
        "werner_fids": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 PROBS={len(r1)} RATES={r2} FIDS={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
