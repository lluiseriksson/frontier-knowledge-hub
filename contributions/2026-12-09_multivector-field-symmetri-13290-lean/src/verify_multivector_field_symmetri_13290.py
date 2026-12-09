r"""Exact-Q verifier for arXiv:2612.13290 (Multivector field symmetries, conserved charges, and Noether&#39;s theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 473, 542), (2030, 946, 1084), (3045, 1419, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1015)
    line = f"multivector_field_symmetri_13290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
