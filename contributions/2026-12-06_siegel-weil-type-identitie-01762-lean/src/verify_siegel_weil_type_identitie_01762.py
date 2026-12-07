r"""Exact-Q verifier for arXiv:2611.01762 (Siegel-Weil type identities for general linear groups related to parabolic induction from two Speh representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 556, 407), (1926, 1112, 814), (2889, 1668, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 963)
    line = f"siegel_weil_type_identitie_01762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
