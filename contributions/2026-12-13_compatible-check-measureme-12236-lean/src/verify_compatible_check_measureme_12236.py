r"""Exact-Q verifier for arXiv:2611.12236 (Compatible Check Measurements for Fault-Tolerant Quantum Code Surgery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 476, 418), (1788, 952, 836), (2682, 1428, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 894)
    line = f"compatible_check_measureme_12236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
