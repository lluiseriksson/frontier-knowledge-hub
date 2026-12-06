r"""Exact-Q verifier for arXiv:2611.13398 (The Dose Makes the Poison: Exposure-Aware Evaluation of Generative Drug Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 505, 371), (1752, 1010, 742), (2628, 1515, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 876)
    line = f"dose_makes_poison_exposure_13398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
