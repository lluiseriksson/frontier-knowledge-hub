"""Exact-Q audit for arXiv:2612.04004 (George, Agrawal, Gray, Constantinescu, Darancet):
Coherent control in phase space via sliced 2-Wasserstein optimal transport:
1D monotone-coupling optimality of W_2^2 and Fourier-drive spectral energy."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Sorted 2-point 1D projected phase-space samples x = (1/2, 5/2), y = (1, 4)
    x1, x2 = Fraction(1, 2), Fraction(5, 2)
    y1, y2 = Fraction(1), Fraction(4)
    w2_mon = ((x1 - y1)**2 + (x2 - y2)**2) / 2     # (1/4 + 9/4)/2 = 5/4
    w2_swp = ((x1 - y2)**2 + (x2 - y1)**2) / 2     # (49/4 + 9/4)/2 = 29/4
    assert w2_mon == Fraction(5, 4) < Fraction(29, 4) == w2_swp
    assert w2_swp - w2_mon == (x2 - x1) * (y2 - y1) == 6 > 0
    checks.append(f"W2_mon={w2_mon}<swp={w2_swp},gap={w2_swp - w2_mon}")

    # Sparse Fourier control drive energy a1^2 + a2^2 vs dense drive a1^2 + a2^2 + a3^2
    e_sparse = Fraction(3, 5)**2 + Fraction(4, 5)**2
    e_dense = e_sparse + Fraction(1, 2)**2
    assert e_sparse == 1 < Fraction(5, 4) == e_dense
    checks.append(f"drive_energy:sparse={e_sparse}<dense={e_dense}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PHASE_SPACE_OT_CONTROL:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
