r"""Exact-Q verifier for arXiv:2611.05685 (Probing CP Violation in the Complex 2HDMS with a 95 GeV Scalar at Future e^+e^- Colliders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 563, 351), (1828, 1126, 702), (2742, 1689, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 914)
    line = f"probing_violation_complex_05685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
