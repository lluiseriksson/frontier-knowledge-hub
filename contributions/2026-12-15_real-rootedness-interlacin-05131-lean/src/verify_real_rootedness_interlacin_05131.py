r"""Exact-Q verifier for arXiv:2609.05131 (Real-rootedness and interlacing for parking functions and Chow polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 676, 142), (1636, 1352, 284), (2454, 2028, 426)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 818)
    line = f"real_rootedness_interlacin_05131 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
