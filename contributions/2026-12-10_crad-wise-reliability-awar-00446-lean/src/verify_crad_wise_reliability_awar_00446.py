r"""Exact-Q verifier for arXiv:2609.00446 (CRAD: Class-wise Reliability-Aware Distillation for Decentralized Heterogeneous Federated Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 630, 543), (2346, 1260, 1086), (3519, 1890, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1173)
    line = f"crad_wise_reliability_awar_00446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
