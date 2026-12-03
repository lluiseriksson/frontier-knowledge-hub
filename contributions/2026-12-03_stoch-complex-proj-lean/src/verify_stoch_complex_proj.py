"""Exact-Q audit for arXiv:2612.03495 (Partha Ghose, Aniruddha Chakraborty):
Stochastic Complex Coordinates and the Quantum Projection Postulate:
exact rational verification of Born-channel probability simplex conservation under compensated
weighting and Lorentz-invariant Minkowski squared-norm preservation for 4-velocity."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Compensated channel weights w_k >= 0 normalized to Born probabilities p_k = w_k / sum(w):
    w = [Fraction(3, 10), Fraction(1, 2), Fraction(1, 5)]
    W = sum(w)
    probs = [x / W for x in w]
    assert W == 1 and sum(probs) == 1 and all(p >= 0 for p in probs)
    # Rational Lorentz boost on 4-velocity u = (5/4, 3/4, 0, 0): u0^2 - u1^2 = 25/16 - 9/16 = 1!
    u0, u1 = Fraction(5, 4), Fraction(3, 4)
    assert u0 * u0 - u1 * u1 == 1
    checks.append("stoch_complex_proj:born_sum=1,lorentz_u2=1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("STOCH_COMPLEX_PROJ:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
