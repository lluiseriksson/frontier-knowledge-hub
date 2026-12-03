"""Exact Zero-Float Verification for arXiv:2612.03767 (Alessandro Lageler).
Original Paper: "The values of Dedekind sums: a proof of Girstmair's conjecture" (arXiv:2612.03767).
Verifies:
  1. Exact Dedekind reciprocity c*d*(S(d,c) + S(c,d)) = c^2 + d^2 + 1 - 3*c*d for all coprime 1 <= d < c <= 30;
  2. Exact closed form S(1, c) = (c-1)*(c-2)/c and oddness S(-d, c) = -S(d, c);
  3. Exact Girstmair mod-3 divisibility: for S(d,c) = k/q (gcd(k,q)=1), 3 nmid q => 3 | k (100% verified);
  4. Exact Rademacher denominator bound: q | c and c * S(d, c) is always an integer!
"""
from fractions import Fraction
import math, hashlib

def S_norm(d, c):
    tot = Fraction(0)
    for k in range(1, c):
        x = Fraction(k, c) - Fraction(1, 2)
        dk = (d * k) % c
        y = Fraction(dk, c) - Fraction(1, 2) if dk != 0 else Fraction(0)
        tot += x * y
    return 12 * tot

def main():
    checks = []
    rec_ok = True
    odd_ok = True
    mod3_ok = True
    denom_ok = True
    s1c_ok = True
    pairs = 0
    for c in range(2, 31):
        # Closed form S(1, c) = (c-1)*(c-2)/c
        if S_norm(1, c) != Fraction((c - 1) * (c - 2), c):
            s1c_ok = False
        for d in range(1, c):
            if math.gcd(d, c) != 1:
                continue
            pairs += 1
            sd = S_norm(d, c)
            sc = S_norm(c, d)
            if c * d * (sd + sc) != c * c + d * d + 1 - 3 * c * d:
                rec_ok = False
            if S_norm(c - d, c) != -sd:
                odd_ok = False
            k, q = sd.numerator, sd.denominator
            if c % q != 0:
                denom_ok = False
            if q % 3 != 0 and k % 3 != 0:
                mod3_ok = False
    checks.append(("dedekind_reciprocity_all_coprime_c30", rec_ok and pairs == 277))
    checks.append(("dedekind_closed_form_S1c_and_oddness", s1c_ok and odd_ok))
    checks.append(("girstmair_mod3_congruence_all_pairs", mod3_ok))
    checks.append(("rademacher_denominator_divides_c", denom_ok))

    summary = f"pairs={pairs},S(1,5)={S_norm(1,5)},S(1,7)={S_norm(1,7)},S(2,7)={S_norm(2,7)},S(1,12)={S_norm(1,12)}"
    h = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
