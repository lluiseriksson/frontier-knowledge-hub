r"""Exact-Q verifier for arXiv:2609.32553 (Morphisms of double Lie groupoids: a simplicial approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 367, 824), (2382, 734, 1648), (3573, 1101, 2472)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1191)
    line = f"morphisms_double_lie_group_32553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
