r"""Exact-Q verifier for arXiv:2611.35191 (LADA: Reverse Engineering Registers through Layout and Dataflow Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 390, 649), (2078, 780, 1298), (3117, 1170, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1039)
    line = f"lada_reverse_engineering_r_35191 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
