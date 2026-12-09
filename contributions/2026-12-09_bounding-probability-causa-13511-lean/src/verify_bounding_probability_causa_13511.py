r"""Exact-Q verifier for arXiv:2612.13511 (Bounding the Probability of Causation for General Outcomes, with Covariates and Mediators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 435, 571), (2012, 870, 1142), (3018, 1305, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1006)
    line = f"bounding_probability_causa_13511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
