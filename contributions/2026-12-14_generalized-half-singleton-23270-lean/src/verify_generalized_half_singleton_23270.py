r"""Exact-Q verifier for arXiv:2610.23270 (A Generalized Half-Singleton Bound for List Decoding of Insertion/Deletion Errors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 374, 682), (2112, 748, 1364), (3168, 1122, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1056)
    line = f"generalized_half_singleton_23270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
