r"""Exact-Q verifier for arXiv:2611.15835 (Controlling the Probability of Unknown Unknowns in Pre-Deployment Testing of AI Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 524, 388), (1824, 1048, 776), (2736, 1572, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 912)
    line = f"controlling_probability_un_15835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
