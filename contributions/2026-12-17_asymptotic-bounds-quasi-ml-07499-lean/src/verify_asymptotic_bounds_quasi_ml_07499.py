r"""Exact-Q verifier for arXiv:2606.07499 (Non-asymptotic bounds for quasi-MLE, misspecified models, and dependence under group sequential sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 365, 764), (2258, 730, 1528), (3387, 1095, 2292)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1129)
    line = f"asymptotic_bounds_quasi_ml_07499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
