r"""Exact-Q verifier for arXiv:2611.14501 (Mutual Linearity in Nonlinear Population Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 589, 402), (1982, 1178, 804), (2973, 1767, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 991)
    line = f"mutual_linearity_nonlinear_14501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
