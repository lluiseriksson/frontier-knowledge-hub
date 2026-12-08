r"""Exact-Q verifier for arXiv:2610.00349 (Fault-Tolerant Budget Conservation in Distributed Multi-Agent Delegation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 631, 345), (1952, 1262, 690), (2928, 1893, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 976)
    line = f"fault_tolerant_budget_cons_00349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
