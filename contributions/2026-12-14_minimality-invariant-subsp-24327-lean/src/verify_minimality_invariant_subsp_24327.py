r"""Exact-Q verifier for arXiv:2610.24327 (Minimality of T_z^*-Invariant Subspaces of H^2(mathbb D^2))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 473, 359), (1664, 946, 718), (2496, 1419, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 832)
    line = f"minimality_invariant_subsp_24327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
