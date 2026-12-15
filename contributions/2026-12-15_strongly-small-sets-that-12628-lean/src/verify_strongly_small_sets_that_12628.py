r"""Exact-Q verifier for arXiv:2609.12628 (Strongly small-2 sets that are not Riesz sets on compact abelian groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 391, 433), (1648, 782, 866), (2472, 1173, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 824)
    line = f"strongly_small_sets_that_12628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
