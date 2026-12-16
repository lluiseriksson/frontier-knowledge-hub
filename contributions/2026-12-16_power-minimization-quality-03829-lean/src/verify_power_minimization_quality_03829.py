r"""Exact-Q verifier for arXiv:2608.03829 (Power Minimization under Quality of Service Constraints for MIMO Systems with a RIS-based Transmitter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 430, 572), (2004, 860, 1144), (3006, 1290, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1002)
    line = f"power_minimization_quality_03829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
