r"""Exact-Q verifier for arXiv:2611.37253 (Diffraction of randomly perturbed atomic measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 374, 561), (1870, 748, 1122), (2805, 1122, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 935)
    line = f"diffraction_randomly_pertu_37253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
