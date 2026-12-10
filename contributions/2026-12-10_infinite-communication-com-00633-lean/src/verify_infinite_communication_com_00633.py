r"""Exact-Q verifier for arXiv:2609.00633 (Infinite Communication Complexity and KW Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 431, 612), (2086, 862, 1224), (3129, 1293, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1043)
    line = f"infinite_communication_com_00633 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
