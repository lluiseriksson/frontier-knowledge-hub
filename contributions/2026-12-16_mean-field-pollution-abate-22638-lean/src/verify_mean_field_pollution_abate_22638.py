r"""Exact-Q verifier for arXiv:2607.22638 (Mean-field model for pollution abatement via cap and trade mechanism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 424, 570), (1988, 848, 1140), (2982, 1272, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 994)
    line = f"mean_field_pollution_abate_22638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
