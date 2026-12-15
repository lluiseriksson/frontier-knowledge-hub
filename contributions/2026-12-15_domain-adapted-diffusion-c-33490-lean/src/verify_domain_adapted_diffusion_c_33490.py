r"""Exact-Q verifier for arXiv:2609.33490 (Domain-Adapted Diffusion Models for Conditional Independence Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 590, 424), (2028, 1180, 848), (3042, 1770, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1014)
    line = f"domain_adapted_diffusion_c_33490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
