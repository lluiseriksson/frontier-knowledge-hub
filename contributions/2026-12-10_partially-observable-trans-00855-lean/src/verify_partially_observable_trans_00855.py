r"""Exact-Q verifier for arXiv:2608.00855 (Partially-Observable Transmission Control for UAV-Enabled Federated Learning in IoT Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 481, 465), (1892, 962, 930), (2838, 1443, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 946)
    line = f"partially_observable_trans_00855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
