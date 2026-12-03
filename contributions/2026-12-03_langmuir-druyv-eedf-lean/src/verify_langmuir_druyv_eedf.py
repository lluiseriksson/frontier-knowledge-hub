"""Exact-Q audit for arXiv:2612.02087 (Vladimir I. Kolobov, Robert R. Arslanbekov):
Virtual probes and recovery of electron energy distribution from current-voltage characteristics:
exact rational verification of the discrete Druyvesteyn Langmuir-probe inversion identity:
given discrete electron energy distribution f[0..N-1] >= 0 and probe current-voltage curve
I(V) = sum_{E >= V} (E - V) * f[E], the exact discrete 2nd derivative
I(V - 1) - 2*I(V) + I(V + 1) == f[V] recovers the EXACT electron energy distribution pointwise!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Arbitrary nonnegative discrete EEDF on energies E = 0..6:
    f = [Fraction(1, 2), Fraction(3), Fraction(5), Fraction(4), Fraction(2), Fraction(1), Fraction(1, 4)]
    def I_probe(V):
        return sum((E - V) * f[E] for E in range(len(f)) if E >= V)
    # Exact Druyvesteyn 2nd-difference recovery I(V-1) - 2*I(V) + I(V+1) == f[V] for ALL interior V = 1..5!
    for V in range(1, len(f) - 1):
        rec = I_probe(V - 1) - 2 * I_probe(V) + I_probe(V + 1)
        assert rec == f[V] >= 0
    checks.append("langmuir_druyv_eedf:exact_2nd_diff_recovery=5/5")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LANGMUIR_DRUYV_EEDF:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
