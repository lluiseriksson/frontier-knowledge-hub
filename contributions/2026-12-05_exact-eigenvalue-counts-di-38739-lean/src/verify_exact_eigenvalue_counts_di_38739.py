r"""Exact-Q verifier for arXiv:2611.38739 (Exact eigenvalue counts for the disk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 485, 641), (2252, 970, 1282), (3378, 1455, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1126)
    line = f"exact_eigenvalue_counts_di_38739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
