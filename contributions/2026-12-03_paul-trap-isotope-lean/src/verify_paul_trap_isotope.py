"""Exact-Q audit for arXiv:2612.01421 (P. Lassègues, J. A. L Grondin, N. Vlekken, R. Van Duyse, B. Hendrickx, A. Dorne):
First Demonstration of Isotope-Resolved Spectroscopy with the BICEPS Linear Paul Trap:
exact rational verification of linear Paul-trap Mathieu stability parameter q(m) = C / m:
for fixed RF drive constant C > 0 and two strontium isotopes 0 < m1 < m2 (e.g. 84Sr, 86Sr, 88Sr),
the lighter isotope strictly experiences a larger Mathieu stability parameter q(m1) > q(m2)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    C = Fraction(50)
    for m1, m2 in ((84, 86), (86, 88), (84, 88)):
        q1, q2 = C / m1, C / m2
        assert 0 < q2 < q1
        assert q1 / q2 == Fraction(m2, m1) > 1
    checks.append("paul_trap_isotope:sr_mathieu_q_order=3/3")
    payload = "|".join(checks)
    print("PAUL_TRAP_ISOTOPE:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
