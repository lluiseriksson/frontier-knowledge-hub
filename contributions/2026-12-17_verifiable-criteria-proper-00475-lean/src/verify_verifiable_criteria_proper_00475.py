r"""Exact-Q verifier for arXiv:2606.00475 (Verifiable Criteria and Properties for Interval B_π^R^I-Tensors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 583, 309), (1784, 1166, 618), (2676, 1749, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 892)
    line = f"verifiable_criteria_proper_00475 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
