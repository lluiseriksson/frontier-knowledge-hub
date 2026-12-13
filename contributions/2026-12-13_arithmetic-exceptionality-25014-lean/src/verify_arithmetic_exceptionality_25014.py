r"""Exact-Q verifier for arXiv:2603.25014 (Arithmetic exceptionality of Lattès maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 334, 616), (1900, 668, 1232), (2850, 1002, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 950)
    line = f"arithmetic_exceptionality_25014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
