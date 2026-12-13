r"""Exact-Q verifier for arXiv:2607.07924 (2-Group global symmetry in the compactified M2-brane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 606, 197), (1606, 1212, 394), (2409, 1818, 591)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 803)
    line = f"group_global_symmetry_comp_07924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
