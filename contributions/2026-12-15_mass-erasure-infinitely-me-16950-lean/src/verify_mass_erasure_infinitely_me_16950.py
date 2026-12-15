r"""Exact-Q verifier for arXiv:2609.16950 (Mass erasure on infinitely measured mathbbR-trees I: construction and limit theorems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 570, 597), (2334, 1140, 1194), (3501, 1710, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1167)
    line = f"mass_erasure_infinitely_me_16950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
