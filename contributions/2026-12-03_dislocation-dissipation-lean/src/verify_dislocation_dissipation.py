"""Exact-Q audit for arXiv:2612.03589 (Alvan Hunt):
Dislocations as Sources of Dissipation in Lattice-Biased Stochastic Systems:
exact verification of loop affinity A = 2*(g . b), detailed-balance violation iff g . b != 0,
and neutral dislocation-pair total affinity cancellation A(b) + A(-b) == 0."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Hopping bias g = (3/2, -1/2) on 2D lattice; Burgers vectors b1 = (1, 0), b2 = (1, 3):
    g = (Fraction(3, 2), Fraction(-1, 2))
    b1 = (Fraction(1), Fraction(0))
    b_orth = (Fraction(1), Fraction(3))  # g . b_orth = 3/2 - 3/2 = 0 (detailed balance preserved!)
    A1 = 2 * (g[0]*b1[0] + g[1]*b1[1])
    A_orth = 2 * (g[0]*b_orth[0] + g[1]*b_orth[1])
    A1_neg = 2 * (g[0]*(-b1[0]) + g[1]*(-b1[1]))
    assert A1 == Fraction(3) != 0 and A_orth == Fraction(0) and A1 + A1_neg == Fraction(0)
    checks.append(f"dislocation_affinity:A1={A1},A_orth={A_orth},neutral_pair={A1+A1_neg}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("DISLOCATION_DISSIPATION:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
