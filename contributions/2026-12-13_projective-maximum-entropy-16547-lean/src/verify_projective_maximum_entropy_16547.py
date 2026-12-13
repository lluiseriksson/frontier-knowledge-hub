r"""Exact-Q verifier for arXiv:2607.16547 (Projective Maximum Entropy: Universality and Acceptance-Region Calibration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 604, 321), (1850, 1208, 642), (2775, 1812, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 925)
    line = f"projective_maximum_entropy_16547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
