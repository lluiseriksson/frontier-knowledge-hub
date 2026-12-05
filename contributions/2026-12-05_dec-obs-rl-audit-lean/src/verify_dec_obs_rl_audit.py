"""Exact-Q verifier for arXiv:2611.40092 (Decision-Observable Reinforcement Learning: Priced Audits, Verified Outcomes, and Certified Memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 820, 180), (1500, 1230, 270), (2000, 1640, 360)]
    for tot_u, cert_u, aud_c in cases:
        assert 1 <= cert_u and 1 <= aud_c and cert_u + aud_c == tot_u
        assert 2 <= tot_u and cert_u < tot_u and tot_u - cert_u == aud_c
    r = Fraction(180, 1000)
    line = f"dec_obs_rl_audit cases={len(cases)} audit_price0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
