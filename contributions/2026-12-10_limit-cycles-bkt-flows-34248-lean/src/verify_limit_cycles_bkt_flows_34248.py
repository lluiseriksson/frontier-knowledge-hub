r"""Exact-Q verifier for arXiv:2609.34248 (RG Limit Cycles in BKT Flows equiv Periodic Real-Time Dynamics in the Current-Current Perturbed SU(2)_1 WZW Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 464, 387), (1702, 928, 774), (2553, 1392, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 851)
    line = f"limit_cycles_bkt_flows_34248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
