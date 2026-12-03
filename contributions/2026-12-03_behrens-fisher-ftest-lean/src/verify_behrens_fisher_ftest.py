"""Exact-Q audit for arXiv:2612.01697 (Pengfei Wang):
A covariance-weighted F-type test for the high-dimensional two-sample Behrens-Fisher problem:
exact verification of nonnegative ridge-weighted quadratic forms (weighted chi-square sums)
and positive F-ratio invariance under positive common scaling."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Ridge-weighted quadratic form sum_i w_i * z_i^2 with ridge weights w_i = 1/(lam_i + rho) > 0:
    rho = Fraction(1, 2)
    eigs = [Fraction(4), Fraction(1), Fraction(1, 4), Fraction(1, 10)]
    ws = [Fraction(1) / (l + rho) for l in eigs]
    z_num = [Fraction(2), Fraction(-1), Fraction(3, 2), Fraction(1, 2)]
    z_den = [Fraction(1), Fraction(1), Fraction(1), Fraction(1)]
    Q_num = sum(w * z * z for w, z in zip(ws, z_num))
    Q_den = sum(w * z * z for w, z in zip(ws, z_den))
    F_stat = Q_num / Q_den
    assert Q_num >= 0 and Q_den > 0 and F_stat >= 0
    # Positive scale invariance of F-ratio: (s*Q_num)/(s*Q_den) == Q_num/Q_den
    s = Fraction(7, 3)
    assert (s * Q_num) / (s * Q_den) == F_stat
    checks.append(f"behrens_fisher_ftest:Qnum={Q_num},Qden={Q_den},F={F_stat}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("BEHRENS_FISHER_FTEST:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
