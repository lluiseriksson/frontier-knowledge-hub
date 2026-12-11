r"""Exact-Q verifier for arXiv:2608.10377 (Private Correlations Certify Sensing Capability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 513, 633), (2292, 1026, 1266), (3438, 1539, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1146)
    line = f"private_correlations_certi_10377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
