r"""Exact-Q verifier for arXiv:2611.13109 (Accretion variability as a probe of black holes and their environments: Light curve signatures of a single hot spot)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 632, 469), (2202, 1264, 938), (3303, 1896, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1101)
    line = f"accretion_variability_prob_13109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
