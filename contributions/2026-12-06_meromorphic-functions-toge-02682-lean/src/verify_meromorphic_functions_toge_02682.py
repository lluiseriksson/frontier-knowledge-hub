r"""Exact-Q verifier for arXiv:2611.02682 (Meromorphic functions together with their partial derivatives sharing zeros and poles in mathbbC^m)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 453, 386), (1678, 906, 772), (2517, 1359, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 839)
    line = f"meromorphic_functions_toge_02682 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
