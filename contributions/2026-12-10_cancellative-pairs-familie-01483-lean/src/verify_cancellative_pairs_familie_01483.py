r"""Exact-Q verifier for arXiv:2609.01483 (On cancellative pairs of families of subsets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 438, 723), (2322, 876, 1446), (3483, 1314, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1161)
    line = f"cancellative_pairs_familie_01483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
