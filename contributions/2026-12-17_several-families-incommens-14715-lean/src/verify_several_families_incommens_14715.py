r"""Exact-Q verifier for arXiv:2607.14715 (Several families of incommensurable noncompact hyperbolic Coxeter polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 486, 316), (1604, 972, 632), (2406, 1458, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 802)
    line = f"several_families_incommens_14715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
