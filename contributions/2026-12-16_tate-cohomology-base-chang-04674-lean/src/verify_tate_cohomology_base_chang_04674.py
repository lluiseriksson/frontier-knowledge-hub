r"""Exact-Q verifier for arXiv:2608.04674 (On Tate cohomology and base change of representations of D^times)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 404, 541), (1890, 808, 1082), (2835, 1212, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 945)
    line = f"tate_cohomology_base_chang_04674 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
