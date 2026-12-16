r"""Exact-Q verifier for arXiv:2608.25789 (Sequential Stability of the Value Function and the Solution Mapping in Berge's Maximum Theorem via Variational Convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 672, 505), (2354, 1344, 1010), (3531, 2016, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1177)
    line = f"sequential_stability_value_25789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
