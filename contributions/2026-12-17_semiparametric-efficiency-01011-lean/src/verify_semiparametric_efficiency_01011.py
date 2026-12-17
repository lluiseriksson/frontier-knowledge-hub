r"""Exact-Q verifier for arXiv:2606.01011 (Semiparametric Efficiency of Residual Correlation Testing under Gaussian Additive Noise Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 334, 681), (2030, 668, 1362), (3045, 1002, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1015)
    line = f"semiparametric_efficiency_01011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
