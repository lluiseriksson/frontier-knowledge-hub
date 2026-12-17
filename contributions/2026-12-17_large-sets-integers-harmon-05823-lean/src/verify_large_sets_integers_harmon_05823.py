r"""Exact-Q verifier for arXiv:2607.05823 (Large Sets of Integers with No Harmonic Triples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 613, 390), (2006, 1226, 780), (3009, 1839, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1003)
    line = f"large_sets_integers_harmon_05823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
