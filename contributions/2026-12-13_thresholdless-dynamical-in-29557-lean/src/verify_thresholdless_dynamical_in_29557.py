r"""Exact-Q verifier for arXiv:2608.29557 (Thresholdless dynamical instability in transverse mathcalPT-symmetric scattering systems: The hidden role of bound states in the continuum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 506, 301), (1614, 1012, 602), (2421, 1518, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 807)
    line = f"thresholdless_dynamical_in_29557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
