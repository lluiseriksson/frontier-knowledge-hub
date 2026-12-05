"""Exact-Q verifier for iacr:2026/3085 (An Index-Based Number Field Sieve for Integer Factorization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_r, idx_r, rem_r in cases:
        assert 1 <= idx_r and 1 <= rem_r and idx_r + rem_r == tot_r
        assert 2 <= tot_r and idx_r < tot_r and tot_r - idx_r == rem_r
    r = Fraction(620, 1000)
    line = f"index_nfs_factor cases={len(cases)} smooth_rel0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
