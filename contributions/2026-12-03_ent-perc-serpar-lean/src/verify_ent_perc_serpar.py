"""Exact-Q audit for arXiv:2612.01750 (Kan He, Jinchuan Hou, Jun Shu, Yaqi Zhao):
Scaling Laws for Entanglement Percolation in Series-Parallel Quantum Networks:
exact rational verification of series-vs-parallel entanglement-percolation reliability composition:
for link survival probabilities p1, p2 in (0, 1):
- Series composition p_ser = p1 * p2 < min(p1, p2) (strict decay along chains),
- Parallel composition p_par = 1 - (1 - p1)*(1 - p2) = p1 + p2 - p1*p2 > max(p1, p2) (strict boost!),
- Series-parallel duality: p_ser + p_par == p1 + p2 identically!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    pairs = [
        (Fraction(1, 2), Fraction(1, 2)),
        (Fraction(2, 3), Fraction(3, 4)),
        (Fraction(4, 5), Fraction(1, 3)),
        (Fraction(9, 10), Fraction(4, 5)),
    ]
    for p1, p2 in pairs:
        p_ser = p1 * p2
        p_par = 1 - (1 - p1) * (1 - p2)
        assert p_ser < min(p1, p2) <= max(p1, p2) < p_par < 1
        assert p_ser + p_par == p1 + p2  # exact series-parallel sum identity!
    checks.append("ent_perc_serpar:strict_sandwich=4/4,sum_duality=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ENT_PERC_SERPAR:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
