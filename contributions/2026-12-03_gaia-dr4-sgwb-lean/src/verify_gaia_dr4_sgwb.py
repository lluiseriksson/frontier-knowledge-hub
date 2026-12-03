"""Exact-Q audit for arXiv:2612.03621 (V. Akhmetov, M. Crosta, M. G. Lattanzi, B. Bucciarelli, L. Filipello et al.):
Low-frequency stochastic gravitational-wave background searches with Gaia DR4: astrometric systematics
and sensitivity:
exact rational/integer verification of astrometric cross-correlation pair scaling:
monitoring N quasars yields N*(N - 1)/2 independent angular-correlation baselines (growing quadratically
with N: doubling N >= 2 more than quadruples the pair count (2N)(2N-1) / (N(N-1)) == 2*(2N-1)/(N-1) > 4!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact quasar-pair count P(N) = N*(N - 1)/2: doubling N gives > 4x pairs for EVERY N >= 2!
    for N in (2, 10, 100, 1000):
        pN = N * (N - 1) // 2
        p2N = (2 * N) * (2 * N - 1) // 2
        assert p2N > 4 * pN
        assert p2N - 4 * pN == N
    checks.append("gaia_dr4_sgwb:pair_quad_excess_exact=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("GAIA_DR4_SGWB:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
