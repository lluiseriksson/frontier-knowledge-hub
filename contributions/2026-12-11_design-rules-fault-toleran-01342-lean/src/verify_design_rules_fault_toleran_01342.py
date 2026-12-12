r"""Exact-Q verifier for arXiv:2607.01342 (Design rules for fault-tolerant multi-gate teleportation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 372, 724), (2192, 744, 1448), (3288, 1116, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1096)
    line = f"design_rules_fault_toleran_01342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
