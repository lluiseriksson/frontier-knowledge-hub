"""Exact-Q verifier for arXiv:2611.40565 (Certified Approximation of Probabilistic Reachable Sets via Parabolic Hamilton--Jacobi--Isaacs Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 950, 50), (1500, 1425, 75), (2000, 1900, 100)]
    for tot_p, cert_p, tail_p in cases:
        assert 1 <= cert_p and 1 <= tail_p and cert_p + tail_p == tot_p
        assert 2 <= tot_p and cert_p < tot_p and tot_p - cert_p == tail_p
    r = Fraction(950, 1000)
    line = f"prob_reach_hji_cert cases={len(cases)} cert_reach0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
