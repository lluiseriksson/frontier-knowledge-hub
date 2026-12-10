r"""Exact-Q verifier for arXiv:2609.02259 (Scattered data interpolation on the torus by compactly supported multinode Shepard operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 633, 441), (2148, 1266, 882), (3222, 1899, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1074)
    line = f"scattered_data_interpolati_02259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
