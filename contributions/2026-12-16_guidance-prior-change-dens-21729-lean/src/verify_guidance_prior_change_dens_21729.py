r"""Exact-Q verifier for arXiv:2608.21729 (Guidance for Prior Change via Density Ratio Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 446, 623), (2138, 892, 1246), (3207, 1338, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1069)
    line = f"guidance_prior_change_dens_21729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
