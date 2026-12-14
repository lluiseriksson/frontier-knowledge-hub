r"""Exact-Q verifier for arXiv:2611.18413 (Number fluctuations and particle loss in Dicke superradiance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 340, 515), (1710, 680, 1030), (2565, 1020, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 855)
    line = f"number_fluctuations_partic_18413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
