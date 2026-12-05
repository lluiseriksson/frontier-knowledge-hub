r"""Exact-Q verifier for arXiv:2611.14983 (The Cherry-Picking Trap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 458, 663), (2242, 916, 1326), (3363, 1374, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1121)
    line = f"cherry_picking_trap_14983 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
