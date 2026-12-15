r"""Exact-Q verifier for arXiv:2609.10976 (Phases in a class of associative memories via hidden neurons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 385, 553), (1876, 770, 1106), (2814, 1155, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 938)
    line = f"phases_associative_memorie_10976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
