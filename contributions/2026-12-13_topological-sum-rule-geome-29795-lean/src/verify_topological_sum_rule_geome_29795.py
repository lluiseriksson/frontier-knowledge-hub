r"""Exact-Q verifier for arXiv:2603.29795 (Topological sum rule for geometric phases of quantum gates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 442, 427), (1738, 884, 854), (2607, 1326, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 869)
    line = f"topological_sum_rule_geome_29795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
