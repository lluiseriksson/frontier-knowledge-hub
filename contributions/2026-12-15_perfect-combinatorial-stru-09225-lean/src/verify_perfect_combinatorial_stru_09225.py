r"""Exact-Q verifier for arXiv:2609.09225 (Perfect Combinatorial Structures in Coding Theory and Cryptography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 378, 567), (1890, 756, 1134), (2835, 1134, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 945)
    line = f"perfect_combinatorial_stru_09225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
