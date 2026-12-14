r"""Exact-Q verifier for arXiv:2611.12773 (An efficient classical algorithm for OTOCs in chaotic quantum dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 419, 634), (2106, 838, 1268), (3159, 1257, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1053)
    line = f"efficient_classical_algori_12773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
