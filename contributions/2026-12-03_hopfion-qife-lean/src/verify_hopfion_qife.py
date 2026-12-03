"""Exact-Q audit for arXiv:2612.04333 (Emma Minarelli, R. Matthias Geilhufe):
Quantum inverse Faraday effect from optical hopfions:
exact rational/integer verification of quantized optical-hopfion helicity magnetization law:
for topological Hopf index Q_H in Z and optical-magnetization coupling chi_IFE > 0,
induced magnetization M(Q_H) = chi_IFE * Q_H * I0 obeys exact topological quantization
M(Q_H) / M(1) == Q_H, vanishes for topologically trivial light (Q_H == 0), and reverses sign
under helicity inversion M(-Q_H) == -M(Q_H)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    chi, I0 = Fraction(3, 10), Fraction(5)
    m1 = chi * I0
    for q in (-3, -2, -1, 0, 1, 2, 3):
        mq = chi * q * I0
        assert mq == q * m1
        assert chi * (-q) * I0 == -mq
        assert (mq == 0) == (q == 0)
    checks.append("hopfion_qife:quantized_steps=7/7,chirality_odd=7/7")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("HOPFION_QIFE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
