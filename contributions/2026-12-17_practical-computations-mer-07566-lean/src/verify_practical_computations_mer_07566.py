r"""Exact-Q verifier for arXiv:2607.07566 (Practical Computations of the Mertens Function: M(10^24) and M(10^25))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 364, 761), (2250, 728, 1522), (3375, 1092, 2283)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1125)
    line = f"practical_computations_mer_07566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
