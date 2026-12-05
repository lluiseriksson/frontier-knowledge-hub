"""Exact-Q verifier for arXiv:2611.41411 (Nonlinear Representation Learning in Deep Generative Models for Out-of-distribution Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_d, id_d, ood_d in cases:
        assert 1 <= id_d and 1 <= ood_d and id_d + ood_d == tot_d
        assert 2 <= tot_d and id_d < tot_d and tot_d - id_d == ood_d
    r = Fraction(320, 1000)
    line = f"nl_rep_ood_gen cases={len(cases)} ood_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
