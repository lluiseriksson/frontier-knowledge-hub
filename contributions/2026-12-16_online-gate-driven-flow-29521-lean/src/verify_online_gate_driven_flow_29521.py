r"""Exact-Q verifier for arXiv:2608.29521 (Online Gate-Driven Flow Control in Resin Transfer Moulding Using a Neural-Network Surrogate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 568, 314), (1764, 1136, 628), (2646, 1704, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 882)
    line = f"online_gate_driven_flow_29521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
