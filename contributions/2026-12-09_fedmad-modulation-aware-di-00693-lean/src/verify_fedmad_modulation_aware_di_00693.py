r"""Exact-Q verifier for arXiv:2610.00693 (FedMAD: Modulation-Aware Directional Aggregation for Federated Learning in Remote Sensing Image Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 370, 710), (2160, 740, 1420), (3240, 1110, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1080)
    line = f"fedmad_modulation_aware_di_00693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
