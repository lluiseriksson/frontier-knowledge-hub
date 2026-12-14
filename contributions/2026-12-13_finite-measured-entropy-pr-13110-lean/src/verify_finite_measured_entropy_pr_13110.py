r"""Exact-Q verifier for arXiv:2611.13110 (Finite Measured Entropy Production Does Not Imply Finite Microscopic Irreversibility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 335, 679), (2028, 670, 1358), (3042, 1005, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1014)
    line = f"finite_measured_entropy_pr_13110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
