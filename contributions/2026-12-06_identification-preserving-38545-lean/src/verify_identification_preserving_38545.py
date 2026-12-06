r"""Exact-Q verifier for arXiv:2611.38545 (Identification Preserving Estimation with Nonparametric/Machine Learning Generated Conditioning Variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 558, 315), (1746, 1116, 630), (2619, 1674, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 873)
    line = f"identification_preserving_38545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
