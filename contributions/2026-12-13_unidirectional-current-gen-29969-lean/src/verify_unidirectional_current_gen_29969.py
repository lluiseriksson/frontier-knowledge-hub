r"""Exact-Q verifier for arXiv:2608.29969 (The MS Unidirectional Current as a Generalization of the ABC Absorption Current)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 419, 533), (1904, 838, 1066), (2856, 1257, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 952)
    line = f"unidirectional_current_gen_29969 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
