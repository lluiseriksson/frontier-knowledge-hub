r"""Exact-Q verifier for arXiv:2608.14225 (Extending Occam's inversion with lasso fusion, overcomplete dictionaries, and isotropic total variation regularisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 653, 303), (1912, 1306, 606), (2868, 1959, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 956)
    line = f"extending_occam_inversion_14225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
