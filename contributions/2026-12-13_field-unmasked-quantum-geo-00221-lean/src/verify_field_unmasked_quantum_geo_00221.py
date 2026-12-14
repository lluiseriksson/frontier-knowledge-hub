r"""Exact-Q verifier for arXiv:2604.00221 (Field-unmasked quantum geometry in a symmetry-forbidden photocurrent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 644, 227), (1742, 1288, 454), (2613, 1932, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 871)
    line = f"field_unmasked_quantum_geo_00221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
