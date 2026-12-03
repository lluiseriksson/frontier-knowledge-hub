"""Exact-Q audit for arXiv:2612.00933 (Jing Wang, Song-lin Zhao):
Cauchy matrix approach for H2^a and H3^m_delta equations in the torqued Adler--Bobenko--Suris list:
exact rational verification of the rank-1 Sylvester equation K * M - M * L == r * s^T for
diagonal spectral matrices K = diag(k_i), L = diag(l_j) (k_i != l_j):
the unique Cauchy matrix M_{ij} == (r_i * s_j) / (k_i - l_j) solves K*M - M*L == r*s^T entrywise,
AND the 2x2 Cauchy determinant identity det(1/(k_i - l_j)) == (k1-k2)*(l2-l1)/((k1-l1)(k1-l2)(k2-l1)(k2-l2))!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    k = [Fraction(2), Fraction(5), Fraction(11)]
    l = [Fraction(1), Fraction(3), Fraction(7)]
    r = [Fraction(3), Fraction(-2), Fraction(5)]
    s = [Fraction(1), Fraction(4), Fraction(-3)]
    M = [[(r[i] * s[j]) / (k[i] - l[j]) for j in range(3)] for i in range(3)]
    # Exact rank-1 Sylvester check (K*M - M*L)_{ij} == r_i * s_j for ALL 9 entries:
    for i in range(3):
        for j in range(3):
            assert k[i] * M[i][j] - M[i][j] * l[j] == r[i] * s[j]
    # Exact 2x2 Cauchy determinant identity:
    det_c = (Fraction(1)/(k[0]-l[0]))*(Fraction(1)/(k[1]-l[1])) - (Fraction(1)/(k[0]-l[1]))*(Fraction(1)/(k[1]-l[0]))
    rhs_c = ((k[0]-k[1])*(l[1]-l[0])) / ((k[0]-l[0])*(k[0]-l[1])*(k[1]-l[0])*(k[1]-l[1]))
    assert det_c == rhs_c
    checks.append("abs_cauchy_sylv:sylvester_3x3=9/9,cauchy_det2=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ABS_CAUCHY_SYLV:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
