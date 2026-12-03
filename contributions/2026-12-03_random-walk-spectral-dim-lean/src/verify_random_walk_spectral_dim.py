"""Exact-Q audit for arXiv:2612.02009 (Adam Faust):
Positivity bounds & certified crossover test for spectral dimension from random walks:
exact log-convexity P(1)^2 <= P(0)*P(2) for positive mixtures of decaying exponentials
P(t) = w1*a^t + w2*b^t (w1, w2 >= 0)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Lazy random walk return probability: positive mixture P(t) = w1*a^t + w2*b^t
    w1, w2 = Fraction(2, 5), Fraction(3, 5)
    a, b = Fraction(4, 5), Fraction(1, 3)
    P = [w1 * a**t + w2 * b**t for t in range(5)]
    # Exact log-convexity P(t)^2 <= P(t-1)*P(t+1) for all t = 1, 2, 3
    for t in range(1, 4):
        gap = P[t - 1] * P[t + 1] - P[t] * P[t]
        assert gap == w1 * w2 * (a**(t - 1)) * (b**(t - 1)) * (a - b)**2 > 0
        assert P[t + 1] < P[t] < P[t - 1]
    checks.append(f"spectral_dim_logconvex:P0={P[0]},P2={P[2]},gap_pos=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("RANDOM_WALK_SPECTRAL_DIM:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
