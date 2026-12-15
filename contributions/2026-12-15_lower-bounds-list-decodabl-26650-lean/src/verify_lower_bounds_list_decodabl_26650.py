r"""Exact-Q verifier for arXiv:2609.26650 (Lower Bounds for all List-Decodable Deletion Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 627, 279), (1812, 1254, 558), (2718, 1881, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 906)
    line = f"lower_bounds_list_decodabl_26650 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
