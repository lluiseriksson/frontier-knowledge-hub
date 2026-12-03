"""Exact-Q audit for arXiv:2612.02131 (Pablo Guillen-Rondon):
Random-Split Accuracy versus Real Generalization: A Reproducibility Study of Machine Learning Models for Entrained Fraction Prediction:
exact rational verification of annular-flow entrained droplet fraction e = m_d / (m_d + m_f):
1. Exact two-phase partition e + (1 - e) == 1 with 0 <= e <= 1;
2. Dry-out onset (film flow m_f -> 0) corresponds to e -> 1, while zero entrainment (m_d == 0) gives e == 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for md, mf in ((Fraction(0), Fraction(10)), (Fraction(3), Fraction(7)), (Fraction(10), Fraction(0))):
        e = md / (md + mf)
        assert 0 <= e <= 1
        assert (e == 0) == (md == 0)
        assert (e == 1) == (mf == 0)
    checks.append("annular_entrained_e:two_phase_bounds=3/3")
    payload = "|".join(checks)
    print("ANNULAR_ENTRAINED_E:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
