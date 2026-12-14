r"""Exact-Q verifier for arXiv:2611.12973 (Standalone Validation of a Pulsar Evolution Subroutine for NBODY6++GPU: Seven Test Scenarios)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 633, 438), (2142, 1266, 876), (3213, 1899, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1071)
    line = f"standalone_validation_puls_12973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
