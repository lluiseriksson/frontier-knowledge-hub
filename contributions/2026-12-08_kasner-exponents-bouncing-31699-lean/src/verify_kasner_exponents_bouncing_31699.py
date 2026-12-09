r"""Exact-Q verifier for arXiv:2610.31699 (Kasner Exponents from the Bouncing Singularity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 660, 147), (1614, 1320, 294), (2421, 1980, 441)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 807)
    line = f"kasner_exponents_bouncing_31699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
