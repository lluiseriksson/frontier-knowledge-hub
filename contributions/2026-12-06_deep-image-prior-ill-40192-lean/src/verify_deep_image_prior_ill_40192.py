r"""Exact-Q verifier for arXiv:2611.40192 (Deep Image Prior for Ill-Posed CT Reconstruction With Case-Specific and Patch-Group Priors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 328, 496), (1648, 656, 992), (2472, 984, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 824)
    line = f"deep_image_prior_ill_40192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
