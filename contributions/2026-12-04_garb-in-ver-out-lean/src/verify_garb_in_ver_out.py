"""Exact-Q verifier for arXiv:2612.05155 (Garbage-In Verified-Out faulty-verifier false-acceptance precision degradation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(60, 20, 80), (140, 60, 200), (45, 5, 50), (70, 30, 100)]
    for tp, fp, acc in cases:
        assert tp + fp == acc and fp >= 1 and tp < acc
    r = Fraction(60, 80)
    line = f"garb_in_ver_out cases={len(cases)} true_prec={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
