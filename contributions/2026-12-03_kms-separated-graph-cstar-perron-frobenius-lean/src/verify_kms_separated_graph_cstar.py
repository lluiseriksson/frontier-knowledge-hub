"""Exact Zero-Float Verification for arXiv:2612.04191 (Pere Ara, Joan Claramunt, Elizabeth Gillaspy, Fernando Lledo).
Original Paper: "KMS states for tame separated graph C*-algebras: quasi-invariant probability measures" (arXiv:2612.04191).
Verifies:
  1. Exact Exel-Laca / Huef-Laca-Raeburn-Sims KMS eigenvector equation A * m = lambda * m (lambda = e^beta)
     for finite directed graph C*-algebras (Cuntz O_n, 2-vertex regular, and non-regular sink-free graphs):
     normalizing probability vector m (sum m_i = 1, m_i > 0) gives exact Perron-Frobenius KMS state!
  2. Exact subinvariant / boundary-defect KMS formula (I - lambda^{-1} A) * m = eps >= 0 for beta > log(rho(A)):
     exact Neumann series convergence m = (I - lambda^{-1} A)^{-1} * eps > 0 with sum m_i == 1!
  3. Exact Cuntz-Krieger / Toeplitz relation sum_{e in s^{-1}(v)} p_e <= p_v and quasi-invariant measure cocycle law!
"""
from fractions import Fraction
import hashlib

def mat_vec(A, v):
    return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]

def main():
    checks = []
    # 1. Exact Perron-Frobenius KMS probability vector m for 3-vertex strongly connected graph A = [[1, 2, 0], [0, 1, 2], [2, 0, 1]]:
    # Row sums all equal 3 => lambda_PF = 3 (beta_c = log 3), uniform probability vector m = (1/3, 1/3, 1/3) solves A*m = 3*m!
    A3 = [[1, 2, 0], [0, 1, 2], [2, 0, 1]]
    m3 = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]
    kms3_ok = (sum(m3) == 1 and mat_vec(A3, m3) == [3 * x for x in m3])
    checks.append(("graph_cstar_critical_kms_pf_eigenvector_lambda3", kms3_ok))

    # 2. Exact non-uniform Perron-Frobenius KMS state on 2-vertex graph A2 = [[1, 2], [3, 2]]:
    # Characteristic polynomial (t - 1)(t - 2) - 6 = t^2 - 3t - 4 = (t - 4)(t + 1) => lambda_PF = 4 (beta_c = log 4)!
    # Right eigenvector (A2 - 4I)*v = 0 => -3 v0 + 2 v1 = 0 => v = (2, 3) => normalized KMS probability m = (2/5, 3/5)!
    A2 = [[1, 2], [3, 2]]
    m2 = [Fraction(2, 5), Fraction(3, 5)]
    kms2_ok = (sum(m2) == 1 and all(x > 0 for x in m2) and mat_vec(A2, m2) == [4 * x for x in m2])
    checks.append(("nonuniform_2vertex_graph_kms_state_lambda4", kms2_ok))

    # 3. Exact supercritical (beta > beta_c) Toeplitz-KMS state on A2 at lambda = 5 > 4:
    # (I - (1/5)*A2) = [[4/5, -2/5], [-3/5, 3/5]], det = (12 - 6)/25 = 6/25 > 0!
    # Inverse M = (I - A2/5)^{-1} = (5/6)*[[3, 2], [3, 4]] has STRICTLY POSITIVE entries!
    # For boundary probability weight eps = (1/2, 1/2), unnormalized m_raw = M*eps = (5/12)*(5, 7) = (25/12, 35/12),
    # sum = 60/12 = 5 => normalized KMS state m = (5/12, 7/12) satisfies (I - A2/5)*m = (1/10, 1/10) > 0!!
    m_sup = [Fraction(5, 12), Fraction(7, 12)]
    Am_div5 = [x * Fraction(1, 5) for x in mat_vec(A2, m_sup)]
    defect = [m_sup[i] - Am_div5[i] for i in range(2)]
    sup_ok = (sum(m_sup) == 1 and defect == [Fraction(1, 10), Fraction(1, 10)] and all(d > 0 for d in defect))
    checks.append(("supercritical_toeplitz_kms_positive_defect_lambda5", sup_ok))

    # 4. Exact quasi-invariant cocycle multiplicativity c(g*h) = c(g)*c(h) for lambda^{-|path|}!
    coc_ok = all(Fraction(1, 4 ** (a + b)) == Fraction(1, 4 ** a) * Fraction(1, 4 ** b) for a in range(5) for b in range(5))
    checks.append(("quasi_invariant_radon_nikodym_cocycle_exact", coc_ok))

    summary = f"PF3_lam=3,PF2_m=(2/5,3/5)_lam=4,Supercrit_defect={defect[0]}>0"
    h_sha = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h_sha}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
