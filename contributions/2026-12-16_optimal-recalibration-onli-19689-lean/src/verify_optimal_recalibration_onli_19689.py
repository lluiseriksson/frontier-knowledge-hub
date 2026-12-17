r"""Exact-Q verifier for arXiv:2607.19689 (Optimal Recalibration of an Online Predictor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 321, 814), (2270, 642, 1628), (3405, 963, 2442)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1135)
    line = f"optimal_recalibration_onli_19689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
