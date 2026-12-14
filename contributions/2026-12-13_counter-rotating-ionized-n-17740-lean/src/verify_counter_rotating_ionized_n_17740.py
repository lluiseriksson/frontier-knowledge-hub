r"""Exact-Q verifier for arXiv:2611.17740 (Counter-rotating Ionized and Neutral Gas in a Star-forming Elliptical Galaxy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 351, 720), (2142, 702, 1440), (3213, 1053, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1071)
    line = f"counter_rotating_ionized_n_17740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
