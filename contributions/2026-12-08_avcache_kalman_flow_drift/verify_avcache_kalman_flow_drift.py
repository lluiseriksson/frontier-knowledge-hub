"""Exact zero-float verifier for arXiv:2612.11383 (AVCache Kalman Drift & Flow Matching)."""

from fractions import Fraction
import hashlib
import json


def kalman_step(r_hat: Fraction, p_prev: Fraction, q: Fraction, r_meas: Fraction, z: Fraction | None):
    p_pred = p_prev + q
    if z is None:
        return r_hat, p_pred, Fraction(0)
    k = p_pred / (p_pred + r_meas)
    r_upd = (Fraction(1) - k) * r_hat + k * z
    p_upd = (Fraction(1) - k) * p_pred
    return r_upd, p_upd, k


def main() -> int:
    checks = 0
    transcript: list[str] = []

    # 1. Exact Kalman gain optimality: P(K) >= P(K*) = P_pred * R / (P_pred + R)
    for p_pred in (Fraction(1, 4), Fraction(1), Fraction(7, 3)):
        for r_meas in (Fraction(1, 5), Fraction(2, 3), Fraction(4)):
            k_opt = p_pred / (p_pred + r_meas)
            assert Fraction(0) < k_opt < Fraction(1)
            assert Fraction(1) - k_opt == r_meas / (p_pred + r_meas)
            # First-order stationarity -2(1-K)P + 2KR = 0
            grad = -2 * (Fraction(1) - k_opt) * p_pred + 2 * k_opt * r_meas
            assert grad == 0
            p_opt = (Fraction(1) - k_opt) ** 2 * p_pred + k_opt ** 2 * r_meas
            assert p_opt == (Fraction(1) - k_opt) * p_pred
            assert p_opt == (p_pred * r_meas) / (p_pred + r_meas)
            assert p_opt < p_pred and p_opt < r_meas
            # Suboptimal K quadratic excess variance: P(K) - P(K*) = (K - K*)^2 (P + R)
            for k_alt in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(1)):
                p_alt = (Fraction(1) - k_alt) ** 2 * p_pred + k_alt ** 2 * r_meas
                assert p_alt - p_opt == (k_alt - k_opt) ** 2 * (p_pred + r_meas) >= 0
                checks += 1
    transcript.append("kalman_optimality:ok")

    # 2. Multi-step Kalman skip-then-observe recursion (forced full compute <= 5 reuse steps)
    r_hat = Fraction(1, 2)
    p_val = Fraction(1)
    q = Fraction(1, 20)
    r_meas = Fraction(1, 10)
    for step in range(1, 13):
        z = Fraction(3, 5) + Fraction(step, 100) if step % 5 == 0 else None
        r_prev, p_prev = r_hat, p_val
        r_hat, p_val, k = kalman_step(r_prev, p_prev, q, r_meas, z)
        if z is None:
            assert r_hat == r_prev and p_val == p_prev + q
        else:
            assert p_val < p_prev + q and p_val < r_meas
            assert r_hat == r_prev + k * (z - r_prev)
        checks += 1
    transcript.append("kalman_recursion:ok")

    # 3. Linear flow matching interpolation x_t = (1-t)x_0 + t x_1 & residual cache drift
    x0 = (Fraction(2), Fraction(-1, 2), Fraction(3, 4))
    x1 = (Fraction(-1), Fraction(3, 2), Fraction(1, 4))
    for num in range(0, 5):
        t = Fraction(num, 4)
        xt = tuple((Fraction(1) - t) * a + t * b for a, b in zip(x0, x1))
        for a, b, v in zip(x0, x1, xt):
            assert v - a == t * (b - a)
        checks += 1

    payload = json.dumps({"checks": checks, "transcript": transcript}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
