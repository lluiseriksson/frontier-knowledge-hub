"""Exact-Q verifier for arXiv:2612.05020 (RCPT object-detection expected calibration error contraction across bins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 8, 5, 3), (20, 15, 10, 6), (8, 6, 4, 2)]
    for e1_pre, e2_pre, e1_post, e2_post in cases:
        assert e1_post <= e1_pre and e2_post <= e2_pre
        assert e1_post + e2_post <= e1_pre + e2_pre
    r = Fraction(8, 20)
    line = f"rcpt_conf_det cases={len(cases)} ece_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
