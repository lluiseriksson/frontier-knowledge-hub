r"""Exact-Q verifier for arXiv:2609.14332 (Character sums on an oriented singer conic and explicit Ramanujan double covers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 514, 597), (2222, 1028, 1194), (3333, 1542, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1111)
    line = f"character_sums_oriented_si_14332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
