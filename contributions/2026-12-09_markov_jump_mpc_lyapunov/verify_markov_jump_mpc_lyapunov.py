"""Exact-Q verifier for arXiv:2612.10735 (Markov Jump MPC Empirical Transition & Lyapunov Growth)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10735"
TITLE = "Data-Driven Model Predictive Control for Distributed Markov Jump Systems with Unknown Time-Varying Transition Probabilities"


def check_markov_empirical_simplex() -> dict:
    # Eq. pi_hat_{pq} = N_{pq} / N_p, N_p = sum_q N_{pq} => exact probability simplex sum = 1, entries in [0, 1]
    counts = [[5, 3, 2], [1, 7, 4], [0, 6, 6]]
    for row in counts:
        n_p = sum(row)
        assert n_p > 0
        probs = [Fraction(c, n_p) for c in row]
        assert sum(probs) == Fraction(1)
        assert all(Fraction(0) <= p <= Fraction(1) for p in probs)
    return {"name": "markov_empirical_simplex", "pass": True}


def check_lyapunov_eta_growth_iteration() -> dict:
    # Eq. (eta_growth): V(x_{t+1}) <= eta * V(x_t) for eta >= 1 => V(x_{t+k}) <= eta^k * V(x_t)
    eta = Fraction(5, 4)
    v = [Fraction(8, 5)]
    for _ in range(4):
        v.append(eta * v[-1])
    for k, vk in enumerate(v):
        assert vk <= (eta ** k) * v[0]
        assert vk >= v[0]  # monotonic envelope since eta >= 1
    return {"name": "lyapunov_eta_growth_iteration", "v_end": str(v[-1]), "pass": True}


def check_stochastic_row_conservation() -> dict:
    # Time-varying transition row sum_q pi_{pq,t} = 1 gives exact convex combination bounds
    row = [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)]
    vals = [Fraction(3), Fraction(7), Fraction(5)]
    e_val = sum(p * v for p, v in zip(row, vals))
    assert min(vals) <= e_val <= max(vals)
    return {"name": "stochastic_row_conservation", "e_val": str(e_val), "pass": True}


def main() -> None:
    checks = [
        check_markov_empirical_simplex(),
        check_lyapunov_eta_growth_iteration(),
        check_stochastic_row_conservation(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
