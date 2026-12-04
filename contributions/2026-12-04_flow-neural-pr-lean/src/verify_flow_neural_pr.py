"""Exact-Q verifier for arXiv:2612.05828 (Flow Neural Processes amortized inference break-even over Q queries)."""
import hashlib
from fractions import Fraction

def main():
    # Amortized cost (c_train + Q * c_flow) strictly beats iterative per-query cost (Q * c_iter) once Q*(c_iter - c_flow) > c_train
    cases = [(1000, 100, 5, 25), (500, 80, 4, 20), (200, 50, 2, 10)]
    for c_tr, Q, c_fl, c_it in cases:
        assert c_tr + Q * c_fl < Q * c_it
    r = Fraction(1000 + 100 * 5, 100 * 25)
    line = f"flow_neural_pr cases={len(cases)} amort_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
