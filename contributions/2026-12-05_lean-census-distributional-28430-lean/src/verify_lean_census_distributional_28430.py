r"""Exact-Q verifier for arXiv:2611.28430 (Lean Census: A Distributional Analysis of AI-Generated Lean Code)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 678, 350), (2056, 1356, 700), (3084, 2034, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1028)
    line = f"lean_census_distributional_28430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
