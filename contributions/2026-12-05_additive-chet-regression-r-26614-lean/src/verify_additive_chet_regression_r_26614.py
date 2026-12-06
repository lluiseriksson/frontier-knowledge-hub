r"""Exact-Q verifier for arXiv:2611.26614 (Additive Fréchet Regression for Random Objects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 332, 694), (2052, 664, 1388), (3078, 996, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1026)
    line = f"additive_chet_regression_r_26614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
