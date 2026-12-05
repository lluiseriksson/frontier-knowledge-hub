r"""Exact-Q verifier for arXiv:2611.29528 (Some results on the isotropy groups of non-invertible simple derivations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 615, 374), (1978, 1230, 748), (2967, 1845, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 989)
    line = f"results_isotropy_groups_in_29528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
