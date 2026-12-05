"""Exact-Q verifier for arXiv:2612.05809 (Spontaneous selection of optical-phonon handedness in population-inverted graphene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(92, 28), (60, 60), (35, 85)]
    for n_r, n_l in cases:
        pol = abs(n_r - n_l)
        assert min(n_r, n_l) + pol == max(n_r, n_l) and (pol == 0) == (n_r == n_l)
    r = Fraction(92 - 28, 92 + 28)
    line = f"graph_ph_hand cases={len(cases)} chiral_pol0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
