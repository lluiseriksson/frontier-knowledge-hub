"""Exact-Q audit for arXiv:2612.04292 (Milton Alejandro Cuervo Ramirez, Oswald David Gutierrez Cortina, Diego Alejandro Rendon Suaza, Maria Bernarda Salazar Sanchez):
Cost-Dependent Decision Thresholds for Blocking Suspicious Transactions with Machine Learning:
exact rational verification of Bayes Minimum Risk (BMR) fraud-blocking decision rule:
approving a transaction of fraud probability p = num/D and amount A costs expected loss p * A,
while blocking costs administrative review C_rev; blocking beats approving IFF num * A > D * C_rev!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    D = 100
    for num, A, Crev in ((10, 500, 20), (1, 500, 20), (5, 1000, 25), (2, 100, 10)):
        p = Fraction(num, D)
        assert (p * A > Crev) == (num * A > D * Crev)
    checks.append("bmr_fraud_thr:bayes_min_risk_iff=4/4")
    payload = "|".join(checks)
    print("BMR_FRAUD_THR:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
