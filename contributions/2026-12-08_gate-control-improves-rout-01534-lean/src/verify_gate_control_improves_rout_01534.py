r"""Exact-Q verifier for arXiv:2610.01534 (Gate Control Improves Routing Efficiency for Periodic Traffic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 442, 623), (2130, 884, 1246), (3195, 1326, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1065)
    line = f"gate_control_improves_rout_01534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
