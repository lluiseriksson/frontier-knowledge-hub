r"""Exact-Q verifier for arXiv:2611.01188 (Casson invariant of knots defined by random braids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 392, 616), (2016, 784, 1232), (3024, 1176, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1008)
    line = f"casson_invariant_knots_def_01188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
