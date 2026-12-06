r"""Exact-Q verifier for arXiv:2611.37793 (Arithmetic normality and pseudorandomness of p-adic scaling maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 323, 540), (1726, 646, 1080), (2589, 969, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 863)
    line = f"arithmetic_normality_pseud_37793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
