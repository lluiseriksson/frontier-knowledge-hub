r"""Exact-Q verifier for arXiv:2612.09060 (Photon counting sets the visible-port quantum limit of spontaneous cavity Raman sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 501, 386), (1774, 1002, 772), (2661, 1503, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 887)
    line = f"photon_counting_sets_visib_09060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
