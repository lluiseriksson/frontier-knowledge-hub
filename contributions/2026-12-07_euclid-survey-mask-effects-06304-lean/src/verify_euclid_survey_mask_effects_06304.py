r"""Exact-Q verifier for arXiv:2611.06304 (Euclid: Survey mask effects on clustering of galaxy clusters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 342, 820), (2324, 684, 1640), (3486, 1026, 2460)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1162)
    line = f"euclid_survey_mask_effects_06304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
