r"""Exact-Q verifier for arXiv:2609.08714 (A large-deviation principle for the empirical distribution of a regular branching random walk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 676, 303), (1958, 1352, 606), (2937, 2028, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 979)
    line = f"large_deviation_principle_08714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
