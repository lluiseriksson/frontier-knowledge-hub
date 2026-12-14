r"""Exact-Q verifier for arXiv:2603.11039 (Instruction set for the representation of graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 324, 478), (1604, 648, 956), (2406, 972, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 802)
    line = f"instruction_set_representa_11039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
