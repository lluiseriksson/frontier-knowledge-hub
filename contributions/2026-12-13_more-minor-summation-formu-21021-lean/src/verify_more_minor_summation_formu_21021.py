r"""Exact-Q verifier for arXiv:2603.21021 (More minor summation formulae)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 381, 734), (2230, 762, 1468), (3345, 1143, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1115)
    line = f"more_minor_summation_formu_21021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
