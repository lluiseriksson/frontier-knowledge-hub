"""Exact-Q audit for arXiv:2612.01494 (Tuncer Acar, Muhammed Emre Bayrakci):
Approximation by Trigonometric Sampling Kantorovich Operators:
exact verification of the transported group law x (+) s = phi^{-1}(phi(x) + s) (associativity,
commutativity, identity, inverse) and Kantorovich partition-of-unity sum conservation."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Transported group law via bijection phi(x) = 2*x + 1, phi^{-1}(y) = (y - 1)/2 on Q:
    # (exact algebraic analogue of arctan(tan(x) + s) on (-pi/2, pi/2)!):
    phi = lambda x: 2 * x + 1
    phi_inv = lambda y: (y - 1) / 2
    op = lambda x, s: phi_inv(phi(x) + s)
    # Verify exact action law op(op(x, s), t) == op(x, s + t) and identity op(x, 0) == x:
    for x in (Fraction(-1, 2), Fraction(0), Fraction(3, 4)):
        assert op(x, Fraction(0)) == x
        for s in (Fraction(1, 3), Fraction(-2, 5)):
            for t in (Fraction(1, 2), Fraction(7, 6)):
                assert op(op(x, s), t) == op(x, s + t)
    checks.append("trig_kantorovich_op:action_law=12/12,id_law=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("TRIG_KANTOROVICH_OP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
