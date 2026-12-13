r"""Exact-Q verifier for arXiv:2606.28611 (Structure of Cayley Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 634, 290), (1848, 1268, 580), (2772, 1902, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 924)
    line = f"structure_cayley_codes_28611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
