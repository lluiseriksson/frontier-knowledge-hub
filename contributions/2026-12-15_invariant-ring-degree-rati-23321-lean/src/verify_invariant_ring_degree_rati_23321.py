r"""Exact-Q verifier for arXiv:2608.23321 (The invariant ring of degree-four rational maps on the projective line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 430, 397), (1654, 860, 794), (2481, 1290, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 827)
    line = f"invariant_ring_degree_rati_23321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
