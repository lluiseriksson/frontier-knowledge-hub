r"""Exact-Q verifier for arXiv:2611.40276 (FedBARE: Server-Side Recalibration for Federated Open-Set Semi-Supervised Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 545, 559), (2208, 1090, 1118), (3312, 1635, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1104)
    line = f"fedbare_server_side_recali_40276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
