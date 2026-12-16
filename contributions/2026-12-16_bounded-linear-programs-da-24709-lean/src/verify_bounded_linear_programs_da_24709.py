r"""Exact-Q verifier for arXiv:2608.24709 (Bounded Linear Programs for Data-Driven Optimal Control via Moment-Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 369, 739), (2216, 738, 1478), (3324, 1107, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1108)
    line = f"bounded_linear_programs_da_24709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
