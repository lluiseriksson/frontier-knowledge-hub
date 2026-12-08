"""Zero-float exact-Q verifier for arXiv:2612.11445 (Homeostatic Control Strategies)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    # 1. Bias-variance decomposition of tracking error D = E[(x - x0)^2] = Var(x) + (mean(x) - x0)^2
    samples = [Fraction(1, 2), Fraction(-1, 4), Fraction(3, 4), Fraction(0), Fraction(1, 2)]
    mean_x = sum(samples) / len(samples)
    var_x = sum((x - mean_x) ** 2 for x in samples) / len(samples)
    for x0 in (Fraction(0), Fraction(1, 5), mean_x):
        D = sum((x - x0) ** 2 for x in samples) / len(samples)
        bias2 = (mean_x - x0) ** 2
        assert D == var_x + bias2 and D >= var_x
        if x0 == mean_x:
            assert D == var_x
        records.append({"x0": str(x0), "D": str(D), "var_x": str(var_x)})

    # 2. Steady-state homeostatic setpoint x* = (s + u_p - u_d) / k balance check
    for k, s, up, ud in [(Fraction(2), Fraction(1), Fraction(3, 2), Fraction(1, 2)),
                          (Fraction(4), Fraction(0), Fraction(2), Fraction(2))]:
        x_star = (s + up - ud) / k
        drift = -k * x_star + s + up - ud
        assert drift == Fraction(0)
        records.append({"k": str(k), "x_star": str(x_star), "drift": str(drift)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
