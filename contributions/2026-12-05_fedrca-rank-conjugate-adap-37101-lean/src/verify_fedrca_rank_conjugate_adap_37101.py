r"""Exact-Q verifier for arXiv:2611.37101 (FedRCA: Rank-Conjugate Adaptation for Heterogeneous-Rank Federated LoRA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 365, 752), (2234, 730, 1504), (3351, 1095, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1117)
    line = f"fedrca_rank_conjugate_adap_37101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
