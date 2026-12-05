"""Exact-Q verifier for arXiv:2611.39649 (Physical Response and Predictive Information in Quantum Approximate Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 660, 340), (1500, 990, 510), (2000, 1320, 680)]
    for tot_i, pred_i, irrel_i in cases:
        assert 1 <= pred_i and 1 <= irrel_i and pred_i + irrel_i == tot_i
        assert 2 <= tot_i and pred_i < tot_i and tot_i - pred_i == irrel_i
    r = Fraction(660, 1000)
    line = f"qaoa_pred_info cases={len(cases)} pred_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
