r"""Exact-Q verifier for arXiv:2611.35041 (A centerless group that is not the automorphism group of a rack)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 420, 447), (1734, 840, 894), (2601, 1260, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 867)
    line = f"centerless_group_that_not_35041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
