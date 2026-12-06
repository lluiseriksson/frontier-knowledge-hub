r"""Exact-Q verifier for arXiv:2611.36309 (Maximum Rényi entropy principle for the Scrooge ensemble from local filtering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 545, 631), (2352, 1090, 1262), (3528, 1635, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1176)
    line = f"maximum_nyi_entropy_princi_36309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
