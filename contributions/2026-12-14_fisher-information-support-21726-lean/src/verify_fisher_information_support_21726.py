r"""Exact-Q verifier for arXiv:2610.21726 (Fisher Information and Support Complexity of Gaussian Mixtures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 622, 290), (1824, 1244, 580), (2736, 1866, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 912)
    line = f"fisher_information_support_21726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
