"""Exact-Q verifier for multi-species symmetric pairwise interaction force cancellation & MLE quadratic concavity (arXiv:2612.03975)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. 2-species interacting particle system (2 particles of species A, 2 of species B):
    # Symmetric pairwise couplings k_AA = 2, k_BB = 3, k_AB = k_BA = 5/2
    # Force on particle i: F_i = -sum_j k_{s(i),s(j)} * (x_i - x_j)
    # Exact Newton 3rd-law center-of-mass momentum conservation: sum_i F_i == 0 identically!
    x = [Fraction(1, 2), Fraction(3), Fraction(-2, 3), Fraction(5, 2)]
    sp = [0, 0, 1, 1]
    K = [[Fraction(2), Fraction(5, 2)], [Fraction(5, 2), Fraction(3)]]
    forces = [-sum(K[sp[i]][sp[j]] * (x[i] - x[j]) for j in range(4)) for i in range(4)]
    total_force = sum(forces)
    # Exact interaction potential energy U = (1/4) * sum_{i,j} K_{s(i),s(j)} * (x_i - x_j)^2 >= 0
    U = sum(K[sp[i]][sp[j]] * ((x[i] - x[j]) ** 2) for i in range(4) for j in range(4)) / 4
    cons_ok = (total_force == 0 and U > 0)
    ok &= cons_ok
    lines.append(f"multispecies_4particle: sum_F={total_force} U={U}>0 ok={cons_ok}")

    # 2. Exact Gaussian log-likelihood MLE for drift coupling theta:
    # l(theta) = B*theta - (1/2)*A*theta^2 (A > 0) uniquely maximized at theta_hat = B / A with gap (A/2)*(theta - theta_hat)^2!
    A, B = Fraction(12), Fraction(15)
    th_hat = B / A  # 5/4
    ll = lambda th: B * th - (A / 2) * th * th
    mle_ok = all(ll(th_hat) - ll(th) == (A / 2) * ((th - th_hat) ** 2)
                 for th in [Fraction(0), Fraction(1), Fraction(5, 4), Fraction(2), Fraction(3)])
    ok &= mle_ok
    lines.append(f"multispecies_drift_mle: theta_hat={th_hat} exact_quadratic_concavity={mle_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
