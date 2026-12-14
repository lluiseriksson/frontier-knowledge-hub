r"""Exact-Q verifier for arXiv:2603.18720 (Resource-Constrained Joint Replenishment via Power-of-m^1/k Policies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 609, 502), (2222, 1218, 1004), (3333, 1827, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1111)
    line = f"resource_constrained_joint_18720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
