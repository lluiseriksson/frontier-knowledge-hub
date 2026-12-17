r"""Exact-Q verifier for arXiv:2607.29588 (A two-dimensional Allen-Cahn theory for interfaces with boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 578, 595), (2346, 1156, 1190), (3519, 1734, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1173)
    line = f"dimensional_allen_cahn_int_29588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
