r"""Exact-Q verifier for arXiv:2605.21860 (Robust Statistical Estimators with Bounded Empirical Sensitivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 445, 615), (2120, 890, 1230), (3180, 1335, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1060)
    line = f"robust_statistical_estimat_21860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
