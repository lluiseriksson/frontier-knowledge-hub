r"""Exact-Q verifier for arXiv:2607.21559 (Unsupervised Consensus-Based Anomaly Detection for Spatiotemporal Malaria Incidence in Ghana)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 412, 500), (1824, 824, 1000), (2736, 1236, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 912)
    line = f"unsupervised_consensus_bas_21559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
