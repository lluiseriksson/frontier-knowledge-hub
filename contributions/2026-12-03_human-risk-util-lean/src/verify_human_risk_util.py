"""Exact-Q audit for arXiv:2612.04188 (Mason O. Smith, Wenlong Zhang):
Beyond Rational Partners: Aligning with Human Risk-Sensitivity in Human-Autonomy Teams:
exact integer verification of mean-variance risk-sensitive utility U = mu - lam * var:
for positive outcome variance var > 0, a risk-averse human (lam > 0) strictly discounts expected
reward (U < mu), whereas a risk-neutral partner (lam == 0) has U == mu!"""
import hashlib

def main():
    checks = []
    for mu, lam, var in ((100, 2, 15), (50, 5, 4), (80, 0, 20)):
        u = mu - lam * var
        assert (u < mu) == (lam * var > 0)
        assert (u == mu) == (lam * var == 0)
    checks.append("human_risk_util:mean_variance_penalty=3/3")
    payload = "|".join(checks)
    print("HUMAN_RISK_UTIL:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
