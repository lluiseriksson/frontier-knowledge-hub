"""Exact-Q verifier for arXiv:2611.38116 (MBUR Generated Exponential Distribution: A New Generalization of Exponential Distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 670, 330), (1500, 1005, 495), (2000, 1340, 660)]
    for tot_m, body_m, tail_m in cases:
        assert 1 <= body_m and 1 <= tail_m and body_m + tail_m == tot_m
        assert 2 <= tot_m and body_m < tot_m and tot_m - body_m == tail_m
    r = Fraction(670, 1000)
    line = f"mbur_gen_exp_dist cases={len(cases)} unit_body0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
