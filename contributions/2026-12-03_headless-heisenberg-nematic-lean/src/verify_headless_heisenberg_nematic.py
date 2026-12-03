"""Exact-Q audit for arXiv:2612.03731 (Kazuya Saito):
Lattice-Assisted Ordering of Headless Heisenberg Spins into a BKT-like State on a Triangular Lattice:
exact verification of Z_2 head-tail nematic invariance Q(-S) == Q(S) and exact tracelessness
tr(Q) = (Sx^2 - 1/3) + (Sy^2 - 1/3) + (Sz^2 - 1/3) == 0 on unit spin vectors |S|^2 == 1."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact rational unit spin vector S = (2/7, 3/7, 6/7) (4 + 9 + 36 = 49 = 7^2!):
    S = (Fraction(2, 7), Fraction(3, 7), Fraction(6, 7))
    assert S[0]**2 + S[1]**2 + S[2]**2 == Fraction(1)
    # Nematic quadrupole tensor Q_{ab}(S) = S_a * S_b - (1/3) * delta_{ab}:
    def quad(v):
        return [[v[i]*v[j] - (Fraction(1, 3) if i == j else Fraction(0)) for j in range(3)] for i in range(3)]
    Q_pos = quad(S)
    Q_neg = quad((-S[0], -S[1], -S[2]))
    assert Q_pos == Q_neg  # exact head-tail Z_2 invariance!
    assert Q_pos[0][0] + Q_pos[1][1] + Q_pos[2][2] == Fraction(0)  # exact tracelessness!
    checks.append("headless_heisenberg_nematic:z2_inv=9/9,traceless=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("HEADLESS_HEISENBERG_NEMATIC:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
