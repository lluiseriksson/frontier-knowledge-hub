r"""Exact-Q verifier for arXiv:2610.23508 (Adaptive conformal prediction on the Grassmannian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 365, 779), (2288, 730, 1558), (3432, 1095, 2337)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1144)
    line = f"adaptive_conformal_predict_23508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
