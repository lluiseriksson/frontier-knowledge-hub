"""Exact-Q verifier for multiplicative formal group law F_m(x,y) = x + y + u*x*y & K-theory [n]-series (arXiv:2612.04143)."""
from fractions import Fraction
import hashlib

def fm(u, x, y):
    return x + y + u * x * y

def main():
    lines = []
    ok = True

    # 1. Exact formal group law axioms (unit, commutativity, associativity) for F_m(x,y) = x + y + u*x*y
    fgl_ok = True
    for u in [Fraction(0), Fraction(-1), Fraction(1), Fraction(3, 2)]:
        for x in [Fraction(1, 2), Fraction(-2, 3)]:
            for y in [Fraction(3, 4), Fraction(-1, 5)]:
                for z in [Fraction(2, 5), Fraction(-3, 7)]:
                    if fm(u, x, Fraction(0)) != x or fm(u, x, y) != fm(u, y, x):
                        fgl_ok = False
                    if fm(u, fm(u, x, y), z) != fm(u, x, fm(u, y, z)):
                        fgl_ok = False
    ok &= fgl_ok
    lines.append(f"multiplicative_formal_group_law_axioms={fgl_ok}")

    # 2. Multiplicative character homomorphism: 1 + u * F_m(x, y) == (1 + u*x)*(1 + u*y)
    # and n-series [n]_{F_m}(x) satisfies 1 + u * [n](x) == (1 + u*x)^n for n = 1..5!
    char_ok = True
    for u in [Fraction(-1), Fraction(2, 3)]:
        x = Fraction(1, 4)
        cur = Fraction(0)
        for n in range(1, 6):
            cur = fm(u, cur, x)
            if 1 + u * cur != (1 + u * x) ** n:
                char_ok = False
    ok &= char_ok
    lines.append(f"k_theory_nseries_character_identity_n1_5={char_ok}")

    # 3. Formal inverse [-1]_{F_m}(x) = -x / (1 + u*x) satisfies F_m(x, [-1](x)) == 0
    inv_ok = True
    for u, x in [(Fraction(-1), Fraction(1, 3)), (Fraction(2), Fraction(1, 5)), (Fraction(-3, 4), Fraction(2, 5))]:
        ix = -x / (1 + u * x)
        if fm(u, x, ix) != 0:
            inv_ok = False
    ok &= inv_ok
    lines.append(f"formal_group_inverse_exact_zero={inv_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
