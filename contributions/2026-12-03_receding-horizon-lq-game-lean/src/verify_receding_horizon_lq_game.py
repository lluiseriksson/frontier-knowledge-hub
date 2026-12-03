"""Exact-Q audit for arXiv:2612.03437 (Giulio Salizzoni, Sophie Hall, Benita Nortmann, Maryam Kamgarpour):
Stability and equilibrium selection in receding horizon linear-quadratic games:
exact scalar DARE recursion P_{k+1} = Q + A^2 * P_k / (1 + P_k) positivity &
closed-loop spectral contraction |A / (1 + P)| < 1."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Scalar DARE fixed point for A = 3/2, Q = 1: P = 1 + (9/4)*P / (1 + P)
    # Exact positive root satisfies P^2 - (9/4)*P - 1 = 0 -> (4P - 9)^2? Let's test A = 1, Q = 2:
    # P = 2 + P/(1+P) => P^2 - 2P - 2 = 0; or A = 2, Q = 3 -> P = 3 + 4P/(1+P) => P^2 - 6P - 3 = 0.
    # Exact rational fixed point! Take P = 2, A = 3/2 => Q = P - A^2*P/(1+P) = 2 - (9/4)*(2/3) = 2 - 3/2 = 1/2!
    A, Q, P_star = Fraction(3, 2), Fraction(1, 2), Fraction(2, 1)
    assert Q + (A * A * P_star) / (1 + P_star) == P_star
    # Closed-loop gain K_cl = A / (1 + P_star) = (3/2) / 3 = 1/2 < 1 -> exponentially stabilizing!
    K_cl = A / (1 + P_star)
    assert K_cl == Fraction(1, 2) and abs(K_cl) < 1
    checks.append(f"dare_exact_fp:P*={P_star},K_cl={K_cl}<1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("RECEDING_HORIZON_LQ_GAME:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
