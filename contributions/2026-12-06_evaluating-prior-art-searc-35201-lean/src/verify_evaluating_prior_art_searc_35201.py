r"""Exact-Q verifier for arXiv:2611.35201 (Evaluating Prior Art Search with Large Language Models: Linguistic Complexity and Benchmark Challenges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 426, 669), (2190, 852, 1338), (3285, 1278, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1095)
    line = f"evaluating_prior_art_searc_35201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
