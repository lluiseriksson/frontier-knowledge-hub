"""Exact-Q verifier for energy-preserving bistochastic microcanonical dynamics & L^2 purity contraction (arXiv:2612.03620)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. 3-regular symmetric doubly-stochastic transition matrix on 4-state microcanonical energy shell:
    # P_{ij} = 1/3 for i != j, 0 on diagonal (random-regular 3-regular graph K_4!)
    P = [[Fraction(0) if i == j else Fraction(1, 3) for j in range(4)] for i in range(4)]
    # Check microcanonical uniform equilibrium u = [1/4, 1/4, 1/4, 1/4] is exact fixed point P*u = u
    u = [Fraction(1, 4)] * 4
    Pu = [sum(P[i][j] * u[j] for j in range(4)) for i in range(4)]
    eq_ok = (Pu == u)

    # 2. Starting from localized state p_0 = [1, 0, 0, 0] (purity 1):
    # Track exact probability conservation sum(p_t) == 1 AND strict exponential L^2 convergence to u:
    # ||p_t - u||_2^2 = (1/9)^t * ||p_0 - u||_2^2 (spectral gap lambda_2 = -1/3, lambda_2^2 = 1/9!)
    p = [Fraction(1), Fraction(0), Fraction(0), Fraction(0)]
    d0 = sum((p[i] - u[i]) ** 2 for i in range(4))  # 3/4
    conv_ok = True
    for t in range(8):
        dt = sum((p[i] - u[i]) ** 2 for i in range(4))
        if sum(p) != 1 or dt != (Fraction(1, 9) ** t) * d0:
            conv_ok = False
        p = [sum(P[i][j] * p[j] for j in range(4)) for i in range(4)]
    ok &= (eq_ok and conv_ok)
    lines.append(f"k4_regular_microcanonical: uniform_fixed={eq_ok} exact_1_9_t_thermalisation={conv_ok}")

    # 3. 2-state bistochastic mixing step p' = ((1-q)*p0 + q*p1, q*p0 + (1-q)*p1):
    # Exact purity drop ||p||_2^2 - ||p'||_2^2 == 2*q*(1-q)*(p0 - p1)^2 >= 0!
    mix_ok = True
    for q in [Fraction(1, 5), Fraction(1, 3), Fraction(1, 2)]:
        p0, p1 = Fraction(4, 5), Fraction(1, 5)
        n0, n1 = (1 - q) * p0 + q * p1, q * p0 + (1 - q) * p1
        drop = (p0 * p0 + p1 * p1) - (n0 * n0 + n1 * n1)
        if drop != 2 * q * (1 - q) * ((p0 - p1) ** 2) or drop < 0:
            mix_ok = False
    ok &= mix_ok
    lines.append(f"bistochastic_purity_contraction_identity={mix_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
