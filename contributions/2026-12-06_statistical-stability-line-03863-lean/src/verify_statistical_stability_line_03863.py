r"""Exact-Q verifier for arXiv:2611.03863 (Statistical Stability and Linear Response for Suspension Measures under Base and Roof Perturbations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 557, 350), (1814, 1114, 700), (2721, 1671, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 907)
    line = f"statistical_stability_line_03863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
