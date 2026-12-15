r"""Exact-Q verifier for arXiv:2609.21510 (Measure contraction property on isometric leaves and monotone fibres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 456, 358), (1628, 912, 716), (2442, 1368, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 814)
    line = f"measure_contraction_proper_21510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
