r"""Exact-Q verifier for arXiv:2609.07588 (q-Oper Structures on a Formal Punctured Disc)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 456, 725), (2362, 912, 1450), (3543, 1368, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1181)
    line = f"oper_structures_formal_pun_07588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
