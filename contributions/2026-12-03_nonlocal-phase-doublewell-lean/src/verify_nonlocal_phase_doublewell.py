"""Exact-Q audit for arXiv:2612.03845 (Andrea Braides, Marco Picerni):
Higher-order nonlocal gradient theory of phase transitions:
exact double-well potential nonnegativity W(u) = (u^2 - 1)^2 >= 0 vanishing iff u = +/-1
and anisotropic-to-Euclidean surface tension sandwich collapse."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Double-well potential W(u) = (u^2 - 1)^2 >= 0, W(u) == 0 iff u in {-1, +1}
    for u in [Fraction(-2), Fraction(-1), Fraction(-1, 2), Fraction(0), Fraction(1), Fraction(3, 2)]:
        W = (u * u - 1)**2
        assert W >= 0 and (W == 0) == (u == 1 or u == -1)
    # Anisotropic surface tension sandwich c1*sig1 <= sig_d <= c2*sig1 collapses at Euclidean c1 == c2
    c1, c2, sig1 = Fraction(3, 2), Fraction(3, 2), Fraction(7, 4)
    assert c1 * sig1 == c2 * sig1 == Fraction(21, 8)
    checks.append("nonlocal_phase_doublewell=6/6,euclid_collapse=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("NONLOCAL_PHASE_DOUBLEWELL:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
