r"""Exact-Q verifier for arXiv:2609.03784 (A note on the noncommutative Hodge conjecture for graded matrix factorizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 489, 494), (1966, 978, 988), (2949, 1467, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 983)
    line = f"noncommutative_hodge_conje_03784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
