"""Exact-Q verifier for degree-2 Rademacher chaos orthogonality & fixed-split decoupling variance (arXiv:2612.04243)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact degree-2 coupled Rademacher chaos on 4 variables: C(e) = sum_{i<j} a_{ij} e_i e_j
    # Over all 2^4 = 16 sign vectors in {-1,+1}^4: E[C] = 0, E[C^2] = sum_{i<j} a_{ij}^2 (exact Walsh-Rademacher orthogonality!)
    a = {
        (0, 1): Fraction(2), (0, 2): Fraction(-3, 2), (0, 3): Fraction(1, 3),
        (1, 2): Fraction(5, 4), (1, 3): Fraction(-1), (2, 3): Fraction(4, 5),
    }
    signs = [(-1 if (m >> i) & 1 else 1) for m in range(16) for i in range(4)]
    vecs = [[(-1 if (m >> i) & 1 else 1) for i in range(4)] for m in range(16)]
    vals = [sum(coeff * e[i] * e[j] for (i, j), coeff in a.items()) for e in vecs]
    mean_c = sum(vals) / 16
    var_c = sum(v * v for v in vals) / 16
    frob_half = sum(c * c for c in a.values())
    coupled_ok = (mean_c == 0 and var_c == frob_half)
    ok &= coupled_ok
    lines.append(f"coupled_chaos_4var: E[C]={mean_c} E[C^2]={var_c} sum_a_ij^2={frob_half} ok={coupled_ok}")

    # 2. Fixed-split decoupled chaos: split {0,1} vs {2,3}; D(e, e') = sum_{i in {0,1}, j in {2,3}} a_{ij} e_i e'_j
    # Over all 4 * 4 = 16 independent split signs: E[D] = 0, E[D^2] = sum_{i in {0,1}, j in {2,3}} a_{ij}^2!
    s2 = [[(-1 if (m >> i) & 1 else 1) for i in range(2)] for m in range(4)]
    d_vals = [sum(a[(i, j)] * e1[i] * e2[j - 2] for i in [0, 1] for j in [2, 3]) for e1 in s2 for e2 in s2]
    mean_d = sum(d_vals) / 16
    var_d = sum(v * v for v in d_vals) / 16
    split_frob = sum(a[(i, j)] ** 2 for i in [0, 1] for j in [2, 3])
    dec_ok = (mean_d == 0 and var_d == split_frob and var_d <= var_c)
    ok &= dec_ok
    lines.append(f"fixed_split_decoupled_chaos: E[D]={mean_d} E[D^2]={var_d} <= E[C^2]={var_c} ok={dec_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
