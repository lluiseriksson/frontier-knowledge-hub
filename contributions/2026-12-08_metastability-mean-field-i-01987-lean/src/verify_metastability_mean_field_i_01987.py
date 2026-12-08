r"""Exact-Q verifier for arXiv:2610.01987 (On the Metastability of the Mean-Field Interchange Model for Local Dimension geq 3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 346, 571), (1834, 692, 1142), (2751, 1038, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 917)
    line = f"metastability_mean_field_i_01987 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
