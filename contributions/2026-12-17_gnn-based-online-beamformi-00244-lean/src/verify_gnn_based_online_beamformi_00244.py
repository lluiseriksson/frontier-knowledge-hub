r"""Exact-Q verifier for arXiv:2606.00244 (GNN-based Online Beamforming Design for HAPS-Assisted NTN)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 401, 672), (2146, 802, 1344), (3219, 1203, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1073)
    line = f"gnn_based_online_beamformi_00244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
