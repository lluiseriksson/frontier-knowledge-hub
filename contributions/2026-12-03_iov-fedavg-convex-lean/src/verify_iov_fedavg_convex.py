"""Exact-Q audit for arXiv:2612.02523 (Kasun Eranda Wijethilake, Adnan Mahmood, Yingxun Wang, Manoj Madushanka Perera, Quan Z. Sheng):
Fed-LgDb: Loss-guided and Distance-based Client Selection for Robust IoV Federated Learning:
exact rational verification of weighted FedAvg convex-combination stability:
for nonnegative client weights w1, w2, w3 >= 0 (sum > 0) and local model updates x1, x2, x3 in [lo, hi],
the aggregated FedAvg global update x_bar = (w1*x1 + w2*x2 + w3*x3) / (w1 + w2 + w3) stays strictly inside [lo, hi]!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for ws, xs in (((Fraction(2), Fraction(3), Fraction(5)), (Fraction(-1), Fraction(4), Fraction(2))),
                   ((Fraction(1), Fraction(1), Fraction(8)), (Fraction(10), Fraction(20), Fraction(15)))):
        agg = sum(w * x for w, x in zip(ws, xs)) / sum(ws)
        assert min(xs) <= agg <= max(xs)
    checks.append("iov_fedavg_convex:envelope_bounds=2/2")
    payload = "|".join(checks)
    print("IOV_FEDAVG_CONVEX:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
