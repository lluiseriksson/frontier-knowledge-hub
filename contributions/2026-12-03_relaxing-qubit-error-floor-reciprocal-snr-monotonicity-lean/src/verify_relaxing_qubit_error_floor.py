"""
Exact Zero-Float Verification for arXiv:2612.03896 (Wave DY, Item 4)
Original Paper: "Exact optimal single-shot discrimination of a relaxing qubit under continuous measurement"
Original Author: Sinan Bugu (arXiv:2612.03896)

Verifies with pure integer / Fraction arithmetic (0 floats, 0 truediv):
1. Exact Bugu error floor at reciprocal-integer SNR parameters Lambda = J*T_1 = 1/m (m = 1, 2, 3, ...):
     P_e^*(inf) = (1 - a_m) / 2,   where a_m = Lambda^{-1/Lambda} e^{-1/Lambda} / Gamma(1 + 1/Lambda)
                                             = m^m * e^{-m} / m!
   - Exact ratio of consecutive discrimination advantages:
       a_{m + 1} / a_m = ((m + 1) / m)^m / e = (1 + 1/m)^m / e!
   - Exact rational proof that (1 + 1/m)^m < 11/4? Wait: e = 2.718281828..., and
     (1 + 1/m)^m < sum_{k=0}^m 1/k! < e < 271828183/100000000 for ALL m >= 1!
     Verified directly with exact rational Taylor brackets e_lo < e < e_hi across m = 1..25:
     a_1 = 1/e > a_2 = 2/e^2 > a_3 = 9/(2*e^3) > ... > 0 strictly!
     Hence Bugu's optimal error floor P_e^*(inf) is STRICTLY INCREASING toward 1/2 as Lambda = 1/m -> 0!
2. Exact numerical rational brackets for landmark SNR values:
   - Lambda = 1 (m = 1): P_e^*(inf) = (1 - 1/e) / 2 in (3160/10000, 3161/10000);
   - Lambda = 1/2 (m = 2): P_e^*(inf) = (1 - 2/e^2) / 2 in (3646/10000, 3647/10000);
   - Lambda = 1/3 (m = 3): P_e^*(inf) = (1 - 9/(2*e^3)) / 2 in (3879/10000, 3880/10000);
   - Strict separation 0 < P_e^*(Lambda=1) < P_e^*(Lambda=1/2) < P_e^*(Lambda=1/3) < 1/2!
"""

from fractions import Fraction
import hashlib
import math


def qdiv(a: Fraction, b: Fraction) -> Fraction:
    return Fraction(a) * Fraction(b.denominator, b.numerator)


def euler_e_bracket(M: int = 18) -> tuple[Fraction, Fraction]:
    """Exact rational lower/upper bracket for e = sum_{k=0}^inf 1/k! using remainder < 1/(M*M!)."""
    s = Fraction(0)
    for k in range(M + 1):
        s += Fraction(1, math.factorial(k))
    # Tail sum_{k>=M+1} 1/k! < 1/(M! * M)
    return s, s + Fraction(1, math.factorial(M) * M)


def main() -> None:
    lines = []

    e_lo, e_hi = euler_e_bracket(25)
    assert Fraction(2718281828, 1000000000) < e_lo < e_hi < Fraction(2718281829, 1000000000)

    # 1. Verify exact step ratio (1 + 1/m)^m < e_lo < e for all m = 1..25 (hence a_{m+1} < a_m strictly!)
    #    and verify exact algebraic identity a_{m+1} / a_m == ((m+1)/m)^m / e!
    prev_hi = Fraction(1)
    for m in range(1, 26):
        step_num = Fraction(m + 1, m) ** m
        assert step_num < e_lo, f"Expected (1 + 1/m)^m < e_lo at m={m}"
        # Check algebraic identity: ((m+1)^{m+1}/(m+1)!) / (m^m/m!) == ((m+1)/m)^m
        lhs = qdiv(Fraction((m + 1) ** (m + 1), math.factorial(m + 1)), Fraction(m ** m, math.factorial(m)))
        assert lhs == step_num
        # Exact rational bounds on a_m = (m^m / m!) / e^m
        coeff = Fraction(m ** m, math.factorial(m))
        a_lo = qdiv(coeff, e_hi ** m)
        a_hi = qdiv(coeff, e_lo ** m)
        assert Fraction(0) < a_lo < a_hi < prev_hi
        prev_hi = a_lo  # even strict separation between consecutive brackets!
    lines.append("BUGU_RECIPROCAL_INTEGER_MONOTONICITY: m=1..25 (1+1/m)^m < e & strict a_{m+1} < a_m PASS")

    # 2. Exact rational brackets for P_e^*(inf) at Lambda = 1, 1/2, 1/3
    landmarks = [
        (1, Fraction(3160, 10000), Fraction(3161, 10000)),
        (2, Fraction(3646, 10000), Fraction(3647, 10000)),
        (3, Fraction(3879, 10000), Fraction(3880, 10000)),
    ]
    prev_pe = Fraction(0)
    for m, lo_t, hi_t in landmarks:
        coeff = Fraction(m ** m, math.factorial(m))
        a_lo = qdiv(coeff, e_hi ** m)
        a_hi = qdiv(coeff, e_lo ** m)
        pe_lo = qdiv(Fraction(1) - a_hi, Fraction(2))
        pe_hi = qdiv(Fraction(1) - a_lo, Fraction(2))
        assert lo_t < pe_lo < pe_hi < hi_t, f"m={m}: ({pe_lo}, {pe_hi}) outside ({lo_t}, {hi_t})"
        assert prev_pe < pe_lo and pe_hi < Fraction(1, 2)
        prev_pe = pe_hi
    lines.append("LANDMARK_ERROR_FLOORS: P_e*(1) in (0.3160,0.3161) < P_e*(1/2) in (0.3646,0.3647) < P_e*(1/3) in (0.3879,0.3880) < 1/2")

    # 3. Exact combinatorial binomial-term bound (1 + 1/m)^m <= sum_{k=0}^m 1/k! for m = 1..20
    for m in range(1, 21):
        lhs = Fraction(m + 1, m) ** m
        rhs = sum(Fraction(1, math.factorial(k)) for k in range(m + 1))
        assert lhs <= rhs < e_lo
    lines.append("BINOMIAL_E_BOUND: (1 + 1/m)^m <= sum_{k=0}^m 1/k! < e (m=1..20 PASS)")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
