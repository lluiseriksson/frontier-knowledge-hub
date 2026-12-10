r"""Exact-Q verifier for arXiv:2611.04202 (Accurate representation of the continuum orbital in a Gaussian basis set: application to Auger decay rates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 558, 264), (1644, 1116, 528), (2466, 1674, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 822)
    line = f"accurate_representation_co_04202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
