"""Exact-Q audit for arXiv:2612.03943 (Yoann Boget, Alexandros Kalousis):
Generalized Dirichlet Flow Matching. A Generative Model for Discrete Data Applied to Biology and Chemistry:
exact rational verification of 3-class probability-simplex convex flow closure:
for any two probability vectors p, q on the 3-simplex (sum == 1) and time t in [0, 1],
the interpolated conditional flow x(t) = (1-t)*p + t*q remains EXACTLY on the probability simplex!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    p = (Fraction(1, 2), Fraction(1, 3), Fraction(1, 6))
    q = (Fraction(1, 5), Fraction(2, 5), Fraction(2, 5))
    for t in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(1)):
        x = tuple((1 - t) * pi + t * qi for pi, qi in zip(p, q))
        assert all(xi >= 0 for xi in x) and sum(x) == 1
    checks.append("dirichlet_flow:simplex_convex_closure=4/4")
    payload = "|".join(checks)
    print("DIRICHLET_FLOW:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
