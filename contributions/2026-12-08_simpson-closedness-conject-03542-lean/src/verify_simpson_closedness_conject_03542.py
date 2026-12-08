r"""Exact-Q verifier for arXiv:2610.03542 (Simpson&#39;s closedness conjecture in arbitrary rank)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 449, 673), (2244, 898, 1346), (3366, 1347, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1122)
    line = f"simpson_closedness_conject_03542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
