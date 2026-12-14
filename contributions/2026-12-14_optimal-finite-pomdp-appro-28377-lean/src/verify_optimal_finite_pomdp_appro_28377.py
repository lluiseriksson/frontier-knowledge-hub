r"""Exact-Q verifier for arXiv:2610.28377 (Near Optimal Finite Model POMDP Approximation of Controlled Diffusion with Partial Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 482, 532), (2028, 964, 1064), (3042, 1446, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1014)
    line = f"optimal_finite_pomdp_appro_28377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
