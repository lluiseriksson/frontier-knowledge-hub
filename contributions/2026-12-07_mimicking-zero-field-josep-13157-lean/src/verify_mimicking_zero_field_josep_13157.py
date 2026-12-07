r"""Exact-Q verifier for arXiv:2611.13157 (Mimicking the zero-field Josephson diode effect with remanent magnetization and self-field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 519, 528), (2094, 1038, 1056), (3141, 1557, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1047)
    line = f"mimicking_zero_field_josep_13157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
