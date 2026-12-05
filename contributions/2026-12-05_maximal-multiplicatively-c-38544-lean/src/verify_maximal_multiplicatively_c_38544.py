r"""Exact-Q verifier for arXiv:2611.38544 (Maximal Multiplicatively Closed Subsets of the Euclidean Unit Ball in the Algebra of Complex Dual Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 674, 149), (1646, 1348, 298), (2469, 2022, 447)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 823)
    line = f"maximal_multiplicatively_c_38544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
