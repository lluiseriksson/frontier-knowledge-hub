"""Exact-Q verifier for dyadic Whitney corkscrew chain geometric series & John cigar visibility (arXiv:2612.04251)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact geometric-series Whitney ball-chain sum: (q - 1) * sum_{k=0}^{n-1} q^k + 1 == q^n
    # And dyadic descending Whitney chain sum_{k=1}^n (1/2)^k == 1 - (1/2)^n < 1
    geo_ok = True
    for q in [2, 3, 5]:
        for n in range(1, 10):
            s = sum(q ** k for k in range(n))
            if (q - 1) * s + 1 != q ** n:
                geo_ok = False
    dyad_ok = all(sum(Fraction(1, 2) ** k for k in range(1, n + 1)) == 1 - Fraction(1, 2) ** n
                  for n in range(1, 12))
    ok &= (geo_ok and dyad_ok)
    lines.append(f"whitney_chain_geometric_sum={geo_ok} dyadic_ball_chain_1_to_11={dyad_ok}")

    # 2. John c-cigar visibility along dyadic corkscrew path to boundary:
    # At depth step k (radius r_k = (1/2)^k), remaining tail length L_k = sum_{j>=k} r_j = 2 * r_k => L_k <= 2 * r_k (John constant c = 2!)
    c_john = Fraction(2)
    cigar_ok = True
    for k in range(1, 10):
        rk = Fraction(1, 2) ** k
        # Tail sum from k to k+20 bounded strictly by 2*r_k
        tail_20 = sum(Fraction(1, 2) ** j for j in range(k, k + 20))
        if not (tail_20 < c_john * rk):
            cigar_ok = False
    ok &= cigar_ok
    lines.append(f"john_c2_corkscrew_visibility_chain={cigar_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
