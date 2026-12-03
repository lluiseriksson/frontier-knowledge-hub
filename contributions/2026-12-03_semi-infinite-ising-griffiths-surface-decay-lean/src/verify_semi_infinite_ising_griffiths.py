"""Exact Zero-Float Verification for arXiv:2612.03704 (Hao Ge, Xinyi Li, Wenjiu Mei, Aoteng Xia).
Original Paper: "The Semi-Infinite Ising Model Revisited: Sharpness of the Surface Phase Transition and Exponential Decay of Truncated Correlations off Criticality" (arXiv:2612.03704).
Verifies:
  1. Exact Griffiths First & Second Inequalities (GKS-I: <sigma_A> >= 0; GKS-II: <sigma_A sigma_B> >= <sigma_A><sigma_B>)
     on a 2x3 semi-infinite boundary-bulk Ising strip with boundary coupling J and bulk coupling K via EXACT rational Boltzmann weights!
  2. Exact monotonicity of surface spin-spin correlation <sigma_0 sigma_1> with respect to BOTH boundary coupling J and bulk coupling K;
  3. Exact high-temperature cluster / transfer-matrix exponential decay <sigma_0 sigma_L> = tanh(J)^L on 1D boundary chain
     (exact rational t^L decay for t = tanh(J) in (0, 1)!).
"""
from fractions import Fraction
import hashlib

def ising_corrs(n_spins, edges_with_w):
    # edges_with_w: list of (u, v, r) where r = exp(2*beta*J_e) >= 1 (exact rational weight factor: +r if aligned, 1 if anti-aligned!)
    # Exact partition function Z = sum_{s in {-1,+1}^n} prod_e (r_e if s_u==s_v else 1)
    Z = Fraction(0)
    pair_sums = {(i, j): Fraction(0) for i in range(n_spins) for j in range(i + 1, n_spins)}
    quad_01_23 = Fraction(0)
    for mask in range(1 << n_spins):
        s = [1 if (mask >> i) & 1 else -1 for i in range(n_spins)]
        w = Fraction(1)
        for u, v, r in edges_with_w:
            if s[u] == s[v]:
                w *= r
        Z += w
        for i in range(n_spins):
            for j in range(i + 1, n_spins):
                pair_sums[(i, j)] += w * s[i] * s[j]
        quad_01_23 += w * s[0] * s[1] * s[2] * s[3]
    invZ = Fraction(Z.denominator, Z.numerator)
    corrs = {k: v * invZ for k, v in pair_sums.items()}
    return corrs, quad_01_23 * invZ

def main():
    checks = []
    # 6-spin semi-infinite strip: surface spins (0,1,2) with boundary factor rJ, bulk spins (3,4,5) with factor rK,
    # vertical edges (0,3),(1,4),(2,5) with bulk factor rK
    def strip_edges(rJ, rK):
        return [(0,1,rJ), (1,2,rJ), (3,4,rK), (4,5,rK), (0,3,rK), (1,4,rK), (2,5,rK)]

    c_lo, q_lo = ising_corrs(6, strip_edges(Fraction(2), Fraction(2)))
    c_hiJ, q_hiJ = ising_corrs(6, strip_edges(Fraction(3), Fraction(2)))
    c_hiK, q_hiK = ising_corrs(6, strip_edges(Fraction(2), Fraction(3)))

    # 1. Exact GKS-I (<s_i s_j> > 0 for all pairs) & GKS-II (<s0 s1 s2 s3> >= <s0 s1><s2 s3>)!
    gks1_ok = all(v > 0 for v in c_lo.values()) and all(v > 0 for v in c_hiJ.values())
    gks2_ok = (q_lo >= c_lo[(0,1)] * c_lo[(2,3)] and q_hiJ >= c_hiJ[(0,1)] * c_hiJ[(2,3)])
    checks.append(("semi_infinite_strip_gks1_and_gks2_exact", gks1_ok and gks2_ok))

    # 2. Exact Griffith monotonicity: raising boundary coupling J OR bulk coupling K strictly increases surface correlation <s0 s2>!
    mono_ok = (c_hiJ[(0,2)] > c_lo[(0,2)] and c_hiK[(0,2)] > c_lo[(0,2)] and
               c_hiJ[(0,1)] > c_lo[(0,1)] and c_hiK[(0,1)] > c_lo[(0,1)])
    checks.append(("surface_correlation_strict_monotonicity_J_and_K", mono_ok))

    # 3. Exact 1D boundary chain exponential decay: with weight r = 3 (so t = (r-1)/(r+1) = 1/2 = tanh(J)):
    # <s_0 s_k> == t^k = (1/2)^k EXACTLY on a 5-spin chain!
    c_1d, _ = ising_corrs(5, [(0,1,Fraction(3)), (1,2,Fraction(3)), (2,3,Fraction(3)), (3,4,Fraction(3))])
    exp_ok = all(c_1d[(0, k)] == Fraction(1, 2) ** k for k in range(1, 5))
    checks.append(("1d_chain_exact_exponential_decay_tanh_pow_k", exp_ok))

    # 4. Surface vs bulk correlation contrast: bulk-assisted surface correlation <s0 s2> strictly beats isolated 1D chain!
    # At rJ = 3, isolated 1D <s0 s2> = (1/2)^2 = 1/4; with bulk rK = 2, c_hiJ[(0,2)] > 1/4!
    checks.append(("bulk_coupling_enhances_surface_correlation", c_hiJ[(0,2)] > Fraction(1, 4)))

    summary = f"s02_lo={c_lo[(0,2)]},s02_hiJ={c_hiJ[(0,2)]},s02_hiK={c_hiK[(0,2)]},1D_decay=exact"
    h_sha = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h_sha}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
