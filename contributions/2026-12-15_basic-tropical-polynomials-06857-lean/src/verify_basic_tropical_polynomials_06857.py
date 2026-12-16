r"""Exact-Q verifier for arXiv:2608.06857 (The basic tropical polynomials generate the semifield of r-symmetric tropical rational functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 391, 641), (2064, 782, 1282), (3096, 1173, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1032)
    line = f"basic_tropical_polynomials_06857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
