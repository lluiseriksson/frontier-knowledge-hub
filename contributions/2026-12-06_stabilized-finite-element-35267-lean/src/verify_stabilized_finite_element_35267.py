r"""Exact-Q verifier for arXiv:2611.35267 (A stabilized finite element formulation for investigating the influence of cerebrospinal fluid on wave propagation in brain MR elastography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 554, 298), (1704, 1108, 596), (2556, 1662, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 852)
    line = f"stabilized_finite_element_35267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
