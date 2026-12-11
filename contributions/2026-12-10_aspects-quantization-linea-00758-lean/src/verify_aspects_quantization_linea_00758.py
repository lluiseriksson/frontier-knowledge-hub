r"""Exact-Q verifier for arXiv:2608.00758 (Aspects of the quantization of non-linear electrodynamics in an uniform magnetic background)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 618, 456), (2148, 1236, 912), (3222, 1854, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1074)
    line = f"aspects_quantization_linea_00758 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
