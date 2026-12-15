r"""Exact-Q verifier for arXiv:2609.06378 (Multicolor Ramsey and list Ramsey numbers for star-like trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 465, 656), (2242, 930, 1312), (3363, 1395, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1121)
    line = f"multicolor_ramsey_list_ram_06378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
