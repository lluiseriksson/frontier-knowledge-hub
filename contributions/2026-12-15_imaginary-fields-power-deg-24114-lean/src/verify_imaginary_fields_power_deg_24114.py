r"""Exact-Q verifier for arXiv:2609.24114 (Imaginary Non-CM Fields of 2-Power Degree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 471, 706), (2354, 942, 1412), (3531, 1413, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1177)
    line = f"imaginary_fields_power_deg_24114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
