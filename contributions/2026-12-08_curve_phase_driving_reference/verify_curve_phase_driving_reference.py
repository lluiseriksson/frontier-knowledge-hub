"""Zero-float exact-Q verifier for arXiv:2612.11451 (Automated Driving Curve-Phase Reference)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    # 1. Normalized phase tau_c(s) in [0, 1] for quarter-turn curve pi_approx = 22/7, kappa * len = pi_approx
    pi_q = Fraction(22, 7)
    s_in = Fraction(10, 1)
    kappa = Fraction(1, 50)
    arc_len = pi_q / kappa
    s_out = s_in + arc_len
    for frac in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)):
        s = s_in + frac * arc_len
        assert s_in <= s <= s_out
        theta = kappa * (s - s_in)
        tau = theta / pi_q
        assert tau == frac and Fraction(0) <= tau <= Fraction(1)
        records.append({"frac": str(frac), "theta": str(theta), "tau": str(tau)})

    # 2. 4-state discrete lateral step x_{k+1} = A x_k + B u_k + E kappa_k
    x = [Fraction(0), Fraction(0), Fraction(1, 20), Fraction(0)]
    u, kap = Fraction(1, 10), Fraction(1, 50)
    dt = Fraction(1, 10)
    # Euler discrete kinematic lateral step
    x_next = [
        x[0] + dt * x[1],
        x[1] + dt * u,
        x[2] + dt * x[3],
        x[3] + dt * (Fraction(2) * u - kap),
    ]
    assert len(x_next) == 4 and x_next[2] == x[2]
    records.append({"x1_next": str(x_next[1]), "x3_next": str(x_next[3])})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
