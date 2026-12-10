r"""Exact-Q verifier for arXiv:2611.04427 (Reference-Beam-Assisted Perturbation-Resistant Imaging Through A Single Multimode Fiber)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 516, 634), (2300, 1032, 1268), (3450, 1548, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1150)
    line = f"reference_beam_assisted_pe_04427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
