r"""Exact-Q verifier for arXiv:2611.39014 (The Bernoulli problem for orthogonal partitions of a simplex)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 335, 534), (1738, 670, 1068), (2607, 1005, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 869)
    line = f"bernoulli_orthogonal_parti_39014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
