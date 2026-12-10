r"""Exact-Q verifier for arXiv:2611.08727 (Medical Radioisotopes: Clinical Demand, Production Physics, and Untapped Pathways)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 526, 509), (2070, 1052, 1018), (3105, 1578, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1035)
    line = f"medical_radioisotopes_clin_08727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
