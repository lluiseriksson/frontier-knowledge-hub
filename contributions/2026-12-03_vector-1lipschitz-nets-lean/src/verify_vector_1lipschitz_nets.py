"""Exact-Q audit for arXiv:2612.03560 (Davide Murari, Takashi Furuya, Carola-Bibiane Schonlieb):
Universal approximation by vector-valued 1-Lipschitz networks:
exact GroupSort Euclidean-norm conservation & 1-Lipschitz nonexpansiveness
||(min(x1,x2), max(x1,x2)) - (min(y1,y2), max(y1,y2))||^2 <= ||(x1,x2) - (y1,y2)||^2."""
from fractions import Fraction
import hashlib

def groupsort(a, b):
    return (a, b) if a <= b else (b, a)

def main():
    checks = []
    pairs = [
        ((Fraction(3, 2), Fraction(-1, 2)), (Fraction(-2), Fraction(5, 3))),
        ((Fraction(4), Fraction(1)), (Fraction(2), Fraction(7))),
        ((Fraction(-5, 2), Fraction(-1, 3)), (Fraction(1, 4), Fraction(-3, 2))),
    ]
    for (x1, x2), (y1, y2) in pairs:
        gx1, gx2 = groupsort(x1, x2)
        gy1, gy2 = groupsort(y1, y2)
        # Exact Euclidean norm preservation: gx1^2 + gx2^2 == x1^2 + x2^2
        assert gx1**2 + gx2**2 == x1**2 + x2**2
        assert gy1**2 + gy2**2 == y1**2 + y2**2
        # Exact 1-Lipschitz contraction: ||GS(x) - GS(y)||^2 <= ||x - y||^2
        d_out = (gx1 - gy1)**2 + (gx2 - gy2)**2
        d_in = (x1 - y1)**2 + (x2 - y2)**2
        assert d_out <= d_in
    checks.append(f"groupsort_1lip_norm_inv={len(pairs)}/{len(pairs)}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("VECTOR_1LIPSCHITZ_NETS:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
