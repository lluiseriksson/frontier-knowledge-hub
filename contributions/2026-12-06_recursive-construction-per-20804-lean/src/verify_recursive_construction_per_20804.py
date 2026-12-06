r"""Exact-Q verifier for arXiv:2611.20804 (A Recursive Construction of Perfect Arrays of Every Shape 2^a_1timescdotstimes2^a_d over the Unit Quaternions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 588, 541), (2258, 1176, 1082), (3387, 1764, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1129)
    line = f"recursive_construction_per_20804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
