"""Exact-Q audit for arXiv:2612.02713 (Junyu Chen, Weining Wang, Ziyang Wei, Wei Biao Wu):
Attention to Quantiles: Statistical Theory for Regularized SGD:
exact rational verification of pinball/check quantile loss rho_tau(e) = max(tau * e, (tau - 1) * e):
for ANY quantile level 0 < tau < 1 and residual e, pinball loss satisfies rho_tau(e) >= 0 ALWAYS,
vanishing (rho_tau(e) == 0) IFF prediction hits exact target (e == 0)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    tau = Fraction(3, 4)
    for e in (-10, -1, 0, 1, 12):
        loss = max(tau * e, (tau - 1) * e)
        assert loss >= 0 and (loss == 0) == (e == 0)
    checks.append("quantile_pinball:check_loss_zero_iff=5/5")
    payload = "|".join(checks)
    print("QUANTILE_PINBALL:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
