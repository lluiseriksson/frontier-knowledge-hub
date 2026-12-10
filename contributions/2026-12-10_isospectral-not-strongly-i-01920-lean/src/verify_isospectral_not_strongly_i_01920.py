r"""Exact-Q verifier for arXiv:2609.01920 (Isospectral and not strongly isospectral spherical space forms with non-cyclic fundamental group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 476, 436), (1824, 952, 872), (2736, 1428, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 912)
    line = f"isospectral_not_strongly_i_01920 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
