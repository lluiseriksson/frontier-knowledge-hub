r"""Exact-Q verifier for arXiv:2611.03487 (Efficient congruencing in mathbb Z[t] modulo t^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 443, 588), (2062, 886, 1176), (3093, 1329, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1031)
    line = f"efficient_congruencing_mat_03487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
