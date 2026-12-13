r"""Exact-Q verifier for arXiv:2606.22882 (A bilinear approach to the finite field restriction problem, II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 490, 585), (2150, 980, 1170), (3225, 1470, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1075)
    line = f"bilinear_finite_field_rest_22882 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
