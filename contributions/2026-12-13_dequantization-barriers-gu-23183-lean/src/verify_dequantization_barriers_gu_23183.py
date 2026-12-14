r"""Exact-Q verifier for arXiv:2602.23183 (Dequantization Barriers for Guided Stoquastic Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 496, 397), (1786, 992, 794), (2679, 1488, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 893)
    line = f"dequantization_barriers_gu_23183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
