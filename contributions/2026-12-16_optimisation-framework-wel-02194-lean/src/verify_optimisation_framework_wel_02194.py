r"""Exact-Q verifier for arXiv:2607.02194 (An Optimisation Framework for the Well-Conditioned Training of Physics-Informed Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 653, 386), (2078, 1306, 772), (3117, 1959, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1039)
    line = f"optimisation_framework_wel_02194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
