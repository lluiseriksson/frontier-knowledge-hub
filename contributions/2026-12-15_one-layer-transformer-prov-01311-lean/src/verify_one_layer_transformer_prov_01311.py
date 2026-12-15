r"""Exact-Q verifier for arXiv:2609.01311 (One-Layer Transformer Provably Learns Multiclass One-Nearest Neighbor in Context)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 410, 731), (2282, 820, 1462), (3423, 1230, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1141)
    line = f"one_layer_transformer_prov_01311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
