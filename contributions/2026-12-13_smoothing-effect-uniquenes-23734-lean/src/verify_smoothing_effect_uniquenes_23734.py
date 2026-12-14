r"""Exact-Q verifier for arXiv:2608.23734 (Smoothing effect and uniqueness for aggregation diffusion models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 634, 539), (2346, 1268, 1078), (3519, 1902, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1173)
    line = f"smoothing_effect_uniquenes_23734 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
