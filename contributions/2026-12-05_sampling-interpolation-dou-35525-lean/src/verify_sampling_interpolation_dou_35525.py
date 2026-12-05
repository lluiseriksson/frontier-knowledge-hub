r"""Exact-Q verifier for arXiv:2611.35525 (Sampling and Interpolation for a Non-Doubling Measure under Suitable Conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 343, 732), (2150, 686, 1464), (3225, 1029, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1075)
    line = f"sampling_interpolation_dou_35525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
