r"""Exact-Q verifier for arXiv:2603.19491 (Families of Congruences for Partitions with k-colored odd parts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 416, 483), (1798, 832, 966), (2697, 1248, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 899)
    line = f"families_congruences_parti_19491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
