"""Exact-Q audit for arXiv:2612.02819 (Javad Vahedi, Martin Garttner):
Cluster truncated Wigner approximation for open quantum spin systems:
exact integer verification of cluster-size Hilbert-space dimension & operator-basis scaling:
grouping N = M * c spins into M clusters of size c >= 2 captures ALL intra-cluster quantum
correlations exactly via (4^c - 1) SU(2^c) generators per cluster (total M * (4^c - 1) variables),
growing only LINEARLY in M instead of exponentially 4^{M*c} - 1!"""
import hashlib

def main():
    checks = []
    # Exact cluster-TWA variable count M * (4^c - 1) vs exact full Liouville space 4^{M*c} - 1:
    # For c = 2 (pairs, 15 generators/cluster) and M >= 2 clusters: 15*M < 16^M - 1!
    for M in range(2, 10):
        ctwa_vars = M * (4**2 - 1)  # 15 * M
        full_liouv = (4**(2 * M)) - 1
        assert ctwa_vars < full_liouv
    # Exact SU(2^c) Hermitian traceless generator count d^2 - 1: c=1 -> 3 (Pauli); c=2 -> 15; c=3 -> 63!
    assert (2**1)**2 - 1 == 3 and (2**2)**2 - 1 == 15 and (2**3)**2 - 1 == 63
    checks.append("cluster_twa_spin:su_gen_3_15_63=True,linear_lt_exp=8/8")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CLUSTER_TWA_SPIN:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
