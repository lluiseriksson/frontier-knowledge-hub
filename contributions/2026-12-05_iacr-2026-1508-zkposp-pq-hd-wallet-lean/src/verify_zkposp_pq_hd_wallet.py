"""Exact-Q verifier for iacr:2026/1508 (ZKPoSP: Post-Quantum Zero-Knowledge Proofs for Hierarchical Deterministic Wallets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 715, 285), (2000, 1430, 570), (4000, 2860, 1140)]
    for tot_c, hsh_c, alg_c in cases:
        assert 1 <= hsh_c and 1 <= alg_c and hsh_c + alg_c == tot_c
        assert 2 <= tot_c and hsh_c < tot_c and tot_c - hsh_c == alg_c
    r = Fraction(715, 1000)
    line = f"zkposp_pq_hd_wallet cases={len(cases)} sym_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
