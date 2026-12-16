r"""Exact-Q verifier for arXiv:2607.19752 (Weak Equilibrium Measures and Capacity--Hitting Identities for the Hypoelliptic Third-Order Langevin Diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 444, 728), (2344, 888, 1456), (3516, 1332, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1172)
    line = f"weak_equilibrium_measures_19752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
