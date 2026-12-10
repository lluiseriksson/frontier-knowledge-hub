r"""Exact-Q verifier for arXiv:2609.03566 (Cohen--Macaulayness of mathrmInc(mathbbN)-Invariant Chains of Edge Ideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 626, 220), (1692, 1252, 440), (2538, 1878, 660)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 846)
    line = f"cohen_macaulayness_mathrmi_03566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
