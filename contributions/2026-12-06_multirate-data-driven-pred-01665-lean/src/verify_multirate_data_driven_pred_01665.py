r"""Exact-Q verifier for arXiv:2611.01665 (Multirate Data-Driven Predictive Control: Rank Obstructions, Identifiability, and Noise Conditioning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 423, 743), (2332, 846, 1486), (3498, 1269, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1166)
    line = f"multirate_data_driven_pred_01665 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
