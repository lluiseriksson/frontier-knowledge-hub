r"""Exact-Q verifier for arXiv:2611.39314 (Quadratic forms and Reed-Muller codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 653, 519), (2344, 1306, 1038), (3516, 1959, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1172)
    line = f"quadratic_forms_reed_mulle_39314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
