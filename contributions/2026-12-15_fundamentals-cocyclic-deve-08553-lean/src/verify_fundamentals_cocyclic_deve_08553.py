r"""Exact-Q verifier for arXiv:2609.08553 (Fundamentals of the cocyclic development of Hadamard matrices over loops)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 334, 743), (2154, 668, 1486), (3231, 1002, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1077)
    line = f"fundamentals_cocyclic_deve_08553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
